"""Read-only hardware discovery. No environment dumps, device IDs or hostnames."""
import csv
from importlib.metadata import PackageNotFoundError, version
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys

from evals.research.records import validate


VERSION = re.compile(r"[0-9]+(?:\.[0-9]+){0,3}")
DEVICE_NAME = re.compile(r"[A-Za-z0-9 .+/()_-]{1,96}")
LINK = re.compile(r"(?:NV[0-9]+|PIX|PXB|PHB|NODE|SYS|SOC)")
RUNTIMES = ("vllm", "llama-cpp-python", "sglang", "transformers")


def command(args):
    try:
        completed = subprocess.run(args, check=True, capture_output=True, text=True, timeout=20)
        return completed.stdout
    except (OSError, UnicodeError, subprocess.SubprocessError):
        return ""


def parse_nvidia(query, header, topology):
    devices, drivers = [], set()
    for row in csv.reader(query.splitlines(), skipinitialspace=True):
        if len(row) != 4:
            continue
        name, memory, mig, driver = (cell.strip() for cell in row)
        if not DEVICE_NAME.fullmatch(name) or not re.fullmatch(r"[1-9][0-9]*", memory):
            continue
        devices.append({"name": name, "total_mib": int(memory),
                        "mig": mig.lower() if mig.lower() in {"enabled", "disabled"} else "unknown"})
        if VERSION.fullmatch(driver):
            drivers.add(driver)
    cuda = re.search(r"CUDA Version:\s*([0-9]+\.[0-9]+)\b", header)
    lines = [row.split() for row in topology.splitlines() if row.strip()]
    indices = [int(token[3:]) for token in lines[0] if re.fullmatch(r"GPU[0-9]+", token)] if lines else []
    links = []
    for row in lines[1:]:
        if not re.fullmatch(r"GPU[0-9]+", row[0]):
            continue
        source = int(row[0][3:])
        links.extend({"a": source, "b": target, "link": link}
                     for target, link in zip(indices, row[1:]) if source < target and LINK.fullmatch(link))
    return {"driver_version": next(iter(drivers)) if len(drivers) == 1 else None,
            "driver_cuda_max": cuda[1] if cuda else None, "detected": devices, "links": links}


_TORCH_PROBE = """
import json
import torch

visible = []
for slot in range(torch.cuda.device_count()):
    props = torch.cuda.get_device_properties(slot)
    visible.append({"slot": slot, "name": props.name, "total_mib": props.total_memory // 1048576})
print(json.dumps({"version": torch.__version__, "compiled_cuda": torch.version.cuda, "accelerators": visible}))
"""


def parse_torch(output):
    try:
        result = json.loads(output)
        if not isinstance(result, dict) or set(result) != {"version", "compiled_cuda", "accelerators"}:
            return None
        if not isinstance(result["version"], str) or not re.fullmatch(r"[A-Za-z0-9.+_-]{1,64}", result["version"]):
            return None
        cuda = result["compiled_cuda"]
        if cuda is not None and (not isinstance(cuda, str) or not VERSION.fullmatch(cuda)):
            return None
        if not isinstance(result["accelerators"], list):
            return None
        for index, device in enumerate(result["accelerators"]):
            if (not isinstance(device, dict) or set(device) != {"slot", "name", "total_mib"}
                    or type(device["slot"]) is not int or device["slot"] != index
                    or not DEVICE_NAME.fullmatch(device["name"])
                    or type(device["total_mib"]) is not int or device["total_mib"] <= 0):
                return None
        return result
    except (ValueError, KeyError, TypeError):
        return None


def read_system(path):
    try:
        return Path(path).read_text(encoding="ascii").strip()
    except (OSError, UnicodeError):
        return ""


def available_ram():
    if platform.system() != "Linux":
        return None
    ram = re.search(r"^MemAvailable:\s*(\d+)\s+kB", read_system("/proc/meminfo"), re.MULTILINE)
    if not ram:
        return None
    available = int(ram[1]) * 1024
    cap = read_system("/sys/fs/cgroup/memory.max")
    used = read_system("/sys/fs/cgroup/memory.current")
    return min(available, max(0, int(cap) - int(used))) if cap.isdecimal() and used.isdecimal() else available


def cpu_capacity():
    cpu = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count()
    quota = read_system("/sys/fs/cgroup/cpu.max").split()
    if len(quota) == 2 and all(value.isdecimal() and int(value) > 0 for value in quota):
        cap = max(1, (int(quota[0]) + int(quota[1]) - 1) // int(quota[1]))
        return min(cpu, cap) if cpu else cap
    return cpu


def discover(storage, *, probe_torch=False):
    nvidia = parse_nvidia(
        command(["nvidia-smi", "--query-gpu=name,memory.total,mig.mode.current,driver_version",
                 "--format=csv,noheader,nounits"]),
        command(["nvidia-smi"]), command(["nvidia-smi", "topo", "-m"]),
    )
    installed = {}
    for package in RUNTIMES:
        try:
            release = version(package)
        except PackageNotFoundError:
            continue
        if re.fullmatch(r"[A-Za-z0-9.+_-]{1,64}", release):
            installed[package] = release
    release = VERSION.match(platform.release())
    return validate("hardware", {
        "schema_version": "1.0", "platform": {"system": platform.system() or "unknown",
                                             "release": release[0] if release else "unknown",
                                             "architecture": platform.machine() or "unknown"},
        "cpu_count": cpu_capacity(), "ram_available_bytes": available_ram(),
        "disk_available_bytes": shutil.disk_usage(storage).free,
        "python_version": platform.python_version(),
        "nvidia": nvidia, "torch": parse_torch(command([sys.executable, "-c", _TORCH_PROBE])) if probe_torch else None,
        "runtime_versions": installed,
    })


def _cuda_tuple(value):
    return tuple(int(part) for part in value.split(".")[:2]) if value else ()


def prerequisites(report, *, gpu_count=0, gpu_mib=0, ram_bytes=0, disk_bytes=0, full_b200=False):
    validate("hardware", report)
    torch = report["torch"] or {}
    devices = torch.get("accelerators", [])
    problems = []
    if gpu_count or gpu_mib or full_b200:
        if len(devices) < max(1, gpu_count):
            problems.append("Allocated GPUs could not be confirmed by PyTorch or there are too few.")
        if any(device["total_mib"] < gpu_mib for device in devices):
            problems.append("An allocated GPU has less addressable memory than required.")
        if full_b200 and (not devices or any("B200" not in d["name"] or "MIG" in d["name"]
                                             or d["total_mib"] < 100 * 1024 for d in devices)):
            problems.append("A full B200 allocation could not be confirmed.")
        driver = _cuda_tuple(report["nvidia"]["driver_cuda_max"])
        compiled = _cuda_tuple(torch.get("compiled_cuda"))
        if not driver or not compiled or driver < compiled or (full_b200 and compiled < (12, 8)):
            problems.append("The driver and PyTorch CUDA build must be verified for this GPU.")
    for key, threshold in (("ram_available_bytes", ram_bytes), ("disk_available_bytes", disk_bytes)):
        if threshold and (report[key] is None or report[key] < threshold):
            problems.append(f"Insufficient or unverified {key}.")
    return problems
