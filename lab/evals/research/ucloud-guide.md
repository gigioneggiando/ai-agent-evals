# UCloud and Bitten preparation

Status **documentation checked, hardware unverified**. This guide describes a future owner-authorized session. The evaluation package remains independent of the inference runtime.

## Available products and lifecycle

SDU lists full NVIDIA Blackwell B200 GPUs under the `gpu-nvidia-b200` product and MIG under `gpu-nvidia-b200-*-mig`. The catalog lists 192 GB per full card and accounts a MIG as one seventh of a B200 GPU-hour per wall hour. A MIG exposes a slice with its own usable memory. Compare the effective allocation against preflight rather than inferring it from a node specification. Access to up to four full cards is a project assumption supplied by the owner. Application support, allocation, live inventory and duration limits must be checked in the selected project's submission form. UCloud AI inference credits are a separate service from compute job allocation. [UCloud products](https://docs.cloud.sdu.dk/guide/resources-products.html), [SDU allocation guidance](https://escience.sdu.dk/index.php/apply-for-resources/), [Bitten location and service](https://ai.escience.sdu.dk/)

1. Under the approved project verify storage allocation, access, credit expiry, eligible applications and the exact GPU product and wall-time offered. Select a compatible Terminal or project-approved container application. Some applications support full GPUs only. Use its documented container environment and existing permissions. Confirm Linux, the authorized image/flavor, dependency installation policy and compute eligibility in the form. [Terminal](https://docs.cloud.sdu.dk/Apps/terminal.html), [Ubuntu Xfce GPU requirements](https://docs.cloud.sdu.dk/Apps/ubuntu.html), [Submitting jobs](https://docs.cloud.sdu.dk/guide/submitting.html)
2. Mount private project storage in the job and work under `/work`. Keep checkpoints, locks, manifests and raw records in access-controlled project storage and write finalized outputs into the persistent working tree. A saved custom flavor can preserve some installed software where supported. Record its resolved image and software environment, and verify any separately mounted data. A portable local lock and image digest are preferred over mutable flavor names. [Submitting jobs and storage](https://docs.cloud.sdu.dk/guide/submitting.html), [Custom flavors](https://docs.cloud.sdu.dk/guide/custom-flavors.html)
3. Check driver, compiled CUDA, hardware model, allocation and available storage against the approved runtime lock. Choose vLLM as the candidate when model, quantization and optional adapter are supported. Upstream GPU instructions require CUDA 12.8 or newer for B200. Check the selected build's exact CUDA/driver constraints, architecture, Python version, supported model and LoRA mode. Install the approved runtime into a separate environment from the evaluator. A supported CPU/quantized runtime may be evaluated only if needed, under a separately documented configuration. An inference listener should bind to loopback in the same isolated job, with no public links or cross-job ingress enabled. Keep runtime-auth configuration private. [vLLM GPU installation](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/index.html), [supported models](https://docs.vllm.ai/en/latest/models/supported_models/), [LoRA support](https://docs.vllm.ai/en/latest/features/lora/)
4. Inspect the queued/running lifecycle and resource graphs where available. Select job-report sampling if required. During an approved future run checkpoint results before the time limit. Compare expected compute use against project accounting as jobs run. Exhausted allocations can terminate a job. Record termination reasons and preserve interrupted attempts. [Monitoring jobs](https://docs.cloud.sdu.dk/guide/monitoring.html)
5. Stop the job with the UI after flushing results, check project storage and the job output folder, and export only approved artifacts. Validate hashes after transfer. Keep platform-generated job parameter files, job URLs, stdout and raw monitoring records private because they can expose project information. Preserve the manifest, environment lock, checksums and suitable aggregate report. [Job completion, stopping and output](https://docs.cloud.sdu.dk/guide/monitoring.html)

The application is expected to work under the project and app privileges already granted. Root, unrestricted Docker and a user-facing scheduler CLI are unverified assumptions. If the selected image or GPU setup is unavailable, use the platform's supported configuration or contact the institutional operator.

## Read-only preflight

After the owner authorizes a session, from the `lab` directory in the same job as the intended inference environment:

```bash
python -m evals.research preflight private-research/hardware.json --storage /work --torch --full-b200 --gpu-count 1
```

Create the private output directory before running. Add the frozen model's `--gpu-mib`, `--ram-bytes` and `--disk-bytes` thresholds from the sizing worksheet. A nonzero result with a report means allocation or resources are insufficient or unverified. PyTorch reports visible addressable device capacity, including MIG when mapped through the application. NVIDIA management output inventories devices and topology visible to the driver, which may represent more than the job allocation. Neither capacity field measures remaining inference headroom. The optional PyTorch probe runs through the current Python with a timeout. It performs no inference. RAM discovery uses Linux procfs with cgroup v2 where available and marks unknown values explicitly. Sanity-check the actual platform limit independently. The report excludes hostname, serial number, UUID, paths and credentials. Retain the report privately. Parser validation used offline fixtures. GPU behavior is **unverified**.

## Runtime profiles and resource sizing

The [planning-only profiles](runtime-profiles.template.json) use a single full card for the first pilot, optional disjoint independent jobs for throughput or replication, and a two-card tensor-parallel option only for a model exceeding one card's tested capacity. Resolve checkpoint, tokenizer, template, software, image and adapter versions before approval. A LoRA record must link the exact base checkpoint and adapter files or an externally resolved checksum. Validate the selected model/runtime combination before enabling LoRA. Hold generation and context bounds fixed during the pilot. [vLLM parallelism](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/), [vLLM LoRA](https://docs.vllm.ai/en/latest/features/lora/)

| Option | Use when | What to account for |
| --- | --- | --- |
| Single full GPU | The model and bounded KV cache fit with headroom | One cold load, one allocated device, smoke-test peak memory and throughput |
| Independent jobs or data-parallel evaluation | Each worker can host a full replica and the grid can be split | Load and memory per replica, duplicate cached storage, queue delays, disjoint scenario/repeat coordinates |
| Tensor parallel | The model fails the single-card memory budget and the app supports the needed topology | Shard placement, communication, NCCL compatibility, per-device KV workspace and idle time |
| Future training | A separate training protocol requires gradients, optimizer state and checkpoints | Additional memory, data rights, validation design, training costs and separate approval |

Estimates only. Approximate weight memory as parameters ? bytes per parameter plus format overhead. For a standard grouped-query transformer, a first KV estimate is 2 ? layers ? KV heads ? head dimension ? cached tokens ? bytes per KV element ? active sequences, adjusted for sharding, allocator/block size and model behavior. Add runtime workspaces and loaders, and budget disk for caches, snapshots, temp staging, output and a second verified copy. Track model loading time and utilization separately from inference. Allocated GPU-hours are card count ? allocated wall hours. Record startup, idle and shutdown time. Reserve no extra cards solely because they may be available.

## First future experiment checklist

- Approved research design, primary metric, fixed split, scenario grid, repeated-trial plan and stop rules.
- Exact evaluator commit and package/environment lock, model inventory with model/checkpoint/tokenizer/template and quantization revisions, adapter configuration/hash and independent rights approval.
- Project application/image revision, verified GPU type and count, available project storage and documented wall-time/credit limits. A sanitized hardware report and validated runtime smoke test before collecting results.
- Approved private working directory, destination and access, checksummed manifest, fixed trial partitions and independent provenance for each attempt.
- Reviewer quick-start and distinct pseudonyms, approved task package, independent annotation exports, adjudications, and sealed calibration/evaluation inputs when the study uses semantic judgments.
- Retention owner, permissions for approved aggregates and a documented stop/end-of-job review. Initial pilot and production evaluation remain separate decisions.
