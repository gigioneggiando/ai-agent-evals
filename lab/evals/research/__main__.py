"""Manage offline research records and optionally run a read-only preflight."""
import argparse
import json
from pathlib import Path

from jsonschema import ValidationError

from evals.research.preflight import discover, prerequisites
from evals.research.records import KINDS, load, remaining_trials, validate, verify_artifacts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    check = commands.add_parser("validate")
    check.add_argument("kind", choices=KINDS)
    check.add_argument("path", type=Path)
    verify = commands.add_parser("verify")
    verify.add_argument("path", type=Path)
    remaining = commands.add_parser("remaining")
    remaining.add_argument("path", type=Path)
    remaining.add_argument("--shards", type=int, default=1)
    remaining.add_argument("--shard", type=int, default=0)
    hardware = commands.add_parser("preflight")
    hardware.add_argument("path", type=Path)
    hardware.add_argument("--storage", type=Path, default=Path("."))
    hardware.add_argument("--torch", action="store_true")
    hardware.add_argument("--full-b200", action="store_true")
    for flag in ("gpu-count", "gpu-mib", "ram-bytes", "disk-bytes"):
        hardware.add_argument(f"--{flag}", type=int, default=0)
    args = parser.parse_args()
    try:
        if args.action == "preflight":
            if min(args.gpu_count, args.gpu_mib, args.ram_bytes, args.disk_bytes) < 0:
                raise ValueError("Resource requirements must be nonnegative")
            doc = discover(args.storage, probe_torch=args.torch)
            with args.path.open("x", encoding="utf-8") as file:
                file.write(json.dumps(doc, indent=2) + "\n")
            problems = prerequisites(doc, gpu_count=args.gpu_count, gpu_mib=args.gpu_mib,
                                     ram_bytes=args.ram_bytes, disk_bytes=args.disk_bytes, full_b200=args.full_b200)
            print(json.dumps({"warnings": problems}, indent=2))
            return 1 if problems else 0
        doc = load(args.path)
        if args.action == "validate":
            validate(args.kind, doc)
            print(f"Valid {args.kind} v{doc['schema_version']}")
        elif args.action == "verify":
            print(json.dumps(verify_artifacts(doc, args.path.parent), indent=2))
        else:
            print(json.dumps({"remaining_trial_ids": remaining_trials(doc, shards=args.shards, shard=args.shard)}, indent=2))
    except (OSError, ValueError, ValidationError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
