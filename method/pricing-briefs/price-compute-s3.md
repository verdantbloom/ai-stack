# Researcher brief: price-compute-s3 (Sonnet) - NVIDIA software stack, AMD and Intel GPU software

Your agent name: price-compute-s3. Report: pricing/reports/price-compute-s3.md.
Your pages (14, mostly short): cuda, cudnn, cublas, tensorrt, nccl, cutlass, nvidia-gpu-driver,
nvidia-container-toolkit, triton-lang, flashattention, rocm, onednn, openvino, sycl-oneapi.
Do the paid-tier one first: cuda (with NVIDIA AI Enterprise), then the rest.

Focus:
- Licence of each: open source (Apache-2.0, BSD-3-Clause, MIT - quote the repo LICENSE) or free-of-charge
  proprietary under an EULA (CUDA Toolkit EULA, cuDNN SLA, TensorRT SLA, NVIDIA driver licence). For EULA software,
  quote word for word the redistribution clause and the hardware restriction (e.g. the CUDA EULA's limitation to
  NVIDIA GPU systems / the clause on translation layers running CUDA on non-NVIDIA hardware) under "Limits that act
  like prices". Note which parts are open (e.g. NCCL BSD-3, CUTLASS BSD-3, nvidia-container-toolkit Apache-2.0,
  open GPU kernel modules dual MIT/GPL).
- Paid tier: NVIDIA AI Enterprise - per-GPU subscription (1-year, multi-year, perpetual + support, per GPU-hour on
  cloud marketplaces) and what it adds (enterprise support, security patches, production branches, NIM). Find the
  public list price (NVIDIA pricing/licensing guide, NVIDIA AI Enterprise "pricing" page, or the AWS/Azure/GCP
  marketplace listing per GPU-hour). Put the full detail on the cuda page; on cudnn/tensorrt/nccl/cublas/driver
  link to [[ai-stack/products/cuda|CUDA]] and repeat only the headline rate. Also: whether the vGPU / driver
  needs a licence (data-centre driver is free; vGPU needs a licence - quote).
- rocm: licence (MIT/various), AMD support offering if any. onednn: Apache-2.0. openvino: Apache-2.0. sycl-oneapi:
  Intel oneAPI toolkits free; Intel priority support paid (find price or "contact sales"). triton-lang: MIT.
  flashattention: BSD-3-Clause.
- Scenarios: S1, S2 = n/a. S3 = NVIDIA AI Enterprise for 1 GPU for 720 h (formula from annual per-GPU price / 12
  or per GPU-hour marketplace rate x 720), S4 = same as S3 (no storage/egress for software) - else n/a (free).

Known URLs: https://www.nvidia.com/en-us/data-center/products/ai-enterprise/ ,
https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/ (pricing & licensing guide),
https://docs.nvidia.com/cuda/eula/index.html , https://docs.nvidia.com/deeplearning/cudnn/latest/reference/eula.html ,
https://docs.nvidia.com/deeplearning/tensorrt/latest/reference/sla.html , https://github.com/NVIDIA/nccl ,
https://github.com/NVIDIA/cutlass , https://github.com/NVIDIA/nvidia-container-toolkit ,
https://github.com/NVIDIA/open-gpu-kernel-modules , https://github.com/triton-lang/triton ,
https://github.com/Dao-AILab/flash-attention , https://github.com/ROCm/ROCm , https://github.com/uxlfoundation/oneDNN ,
https://github.com/openvinotoolkit/openvino , https://www.intel.com/content/www/us/en/developer/tools/oneapi/overview.html ,
AWS Marketplace listing for NVIDIA AI Enterprise (search "NVIDIA AI Enterprise aws marketplace").

## Common instructions for price-compute researchers (area L10-L14: ML frameworks, kernels, GPU runtimes, OS/containers, compute infrastructure)

You are a Sonnet researcher working for the area lead "price-compute". Edit ONLY the product pages listed in
your slice (wiki/ai-stack/products/<slug>.md). Five other areas are editing other pages at the same time.

Workflow per product (do one product completely, write it, then move to the next - do NOT batch to the end;
your budget can run out):
1. Read the page. Find the pricing/licence page(s). Fetch with WebFetch; if it will not load, try
   `curl -sL -A "Mozilla/5.0" <url>` (one plain command, no pipes), then the vendor docs page, then the newest
   Wayback snapshot (label VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED.
2. Write the "## Pricing" section with the Edit tool, exactly in the shared-rules format (the "Checked 2026-12-08 ·
   pricing page:" line, the table with columns meter | function | rate | granularity / minimum | evidence | source,
   then the six bold lines: **Modifiers:**, **Free tier and credits:**, **Tier gates:**, **Limits that act like
   prices:**, **Idle / hidden costs:**, **Price history (last 12 months):**). Insert it immediately before
   "## Sources" (or replace an existing "## Pricing" section). Append your new source URLs (with "read 2026-12-08"
   and label) to "## Sources". Delete nothing else. Every table row has exactly one evidence label: VERIFIED,
   VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED.
3. Quote licence/pricing text word for word in the table or bold lines (short quotes in "double quotes").
   Never write a rate from memory: a rate you did not read today is UNVERIFIED. "Contact sales" stays "contact
   sales". USD, US list price, region us-east (N. Virginia / East US / us-east1; if a GPU is not offered there use
   us-central1 / the cheapest US region and say which).
4. Free/open-source software: the meter row is "none (software licence)" with the licence quoted (e.g. "Apache
   License 2.0", from the repo LICENSE file or docs), evidence VERIFIED, then any paid/managed/support offering
   priced separately. Free-of-charge proprietary software (NVIDIA EULA etc.): quote the redistribution or
   hardware restriction (e.g. use only with NVIDIA GPUs) under "Limits that act like prices". Platform lock-in
   that acts like a price also belongs under "Limits that act like prices". Short and exact beats long.
5. Price history: for paid products, run the Wayback check from the shared rules (available API at timestamps
   20251208, 20260308, 20260608, 20260908 and the CDX list). If digests differ, fetch the snapshots and compare the
   rates you report. Write "date | change | snapshot URL", or "no change found (Wayback checked 2025-12-08,
   2026-03-08, 2026-06-08, 2026-09-08)", or "not checked" - never invent history. For free software write
   "n/a (free software; licence unchanged)" only if you checked the licence, else "not checked". A Haiku clerk is
   also checking Wayback for the main paid URLs (report at pricing/reports/price-compute-h1.md or -h2.md); if that
   file exists when you get to the price-history line, you may use its findings (cite the snapshot URL).

Scenarios for this area (model tokens do not apply; convert to machine time):
- S1 = 10 minutes of one H100-class GPU (serverless per-second billing where offered, otherwise the minimum
  billable period of an on-demand instance - e.g. if billing is per second with a 60 s minimum, 10 min = 600 s).
- S2 = n/a for this area.
- S3 = one H100-class GPU for 720 hours: on-demand, and the same on spot/preemptible/interruptible, and on a
  1-year commitment (reserved / savings plan / CUD), each separately.
- S4 = S3 (on-demand) + 100 GB storage for a month (block/persistent disk or network volume, say which) + 100 GB
  internet egress.
- Name the exact instance type/SKU. If the smallest H100 shape has 8 GPUs, give the 8-GPU hourly price and the
  per-GPU figure (= price / 8) labelled CALCULATED.
- L10-L13 software: S1-S4 = n/a (free) except a paid tier, e.g. NVIDIA AI Enterprise per GPU-year
  (S3 = 1 GPU for 720 h = one month of the per-GPU subscription; show formula), Docker seats, or a managed
  Kubernetes control plane for 720 hours.
- Every scenario number: show the formula and every rate used, label CALCULATED.

Deliverable 2: pricing/reports/<your-agent-name>.md with, per product: slug | pricing URL | evidence quality |
S1-S4 numbers with formulas (or n/a) | meters (meter as the vendor names it | function it measures | headline rate)
| anything UNVERIFIED. Then a short "Follow-ups" list. Write the report early (after the first product) and
extend it as you go. Your final reply = the report text.

Conventions: wikilinks [[ai-stack/products/<slug>|Name]]; rates always with units, e.g. `$3.93 / GPU-hour`,
`$0.09 / GB`. Today is 2026-12-08.
