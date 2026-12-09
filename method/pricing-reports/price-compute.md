# price-compute report - pricing pass L10-L14 (2026-12-08)

All 39 product pages have a "## Pricing" section in the shared format. A python3 check confirmed, for every page:
"## Pricing" sits before "## Sources", there is a "Checked 2026-12-08" line, all six bold lines are present, the page
grew, and every non-empty line of the pre-pass page (pricing/wiki-before-pricing.tgz) is still there.
Compare page: wiki/ai-stack/compare/pricing-l10-l14.md (meters table for all 39 products, S1-S4 table with Workings,
fine print with quotes, hub links).

## Coverage

| product | Pricing section | evidence quality | pricing URL |
|---|---|---|---|
| aws-ec2 | yes | VERIFIED (AWS page data feeds, Capacity Block page, EBS/VPC); quotas and spot notice UNVERIFIED | https://aws.amazon.com/ec2/pricing/on-demand/ |
| google-compute-engine | yes | SECONDARY rates (gcloud-compute.com SKU mirror; Google page is JS-rendered); VERIFIED billing rule; egress UNVERIFIED | https://cloud.google.com/compute/gpus-pricing |
| azure-vms | yes | VERIFIED (Azure Retail Prices API + pricing pages) | https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/ |
| coreweave | yes | VERIFIED; billing increment UNVERIFIED | https://www.coreweave.com/pricing |
| lambda-cloud | yes | VERIFIED; filesystem rate UNVERIFIED | https://lambda.ai/pricing (redirects to lambda.com/pricing) |
| modal | yes | VERIFIED | https://modal.com/pricing |
| runpod | yes | VERIFIED | https://www.runpod.io/pricing |
| kubernetes | yes | VERIFIED (EKS, GKE, AKS pages + API) | https://aws.amazon.com/eks/pricing/ ; https://cloud.google.com/kubernetes-engine/pricing ; https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/ |
| docker | yes | VERIFIED | https://www.docker.com/pricing/ |
| cuda | yes | VERIFIED | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing |
| cudnn, cublas, tensorrt, nccl, cutlass, nvidia-gpu-driver, nvidia-container-toolkit, triton-lang, flashattention | yes | VERIFIED (licence texts) | EULA/SLA pages or repo LICENSE |
| rocm, onednn, openvino | yes | VERIFIED (licence) | rocm.docs.amd.com licence page / repo LICENSE |
| sycl-oneapi | yes | SECONDARY (Intel pages returned 403) | https://www.intel.com/content/www/us/en/developer/tools/oneapi/commercial-base.html |
| core-ml, metal | yes | VERIFIED (Developer Program fee); runtime licence text UNVERIFIED | https://developer.apple.com/programs/ |
| pytorch, tensorflow, jax, xla, executorch, mlx, onnx-runtime, ggml, firecracker, gvisor | yes | VERIFIED (repo LICENSE) | GitHub LICENSE files |
| opencl, vulkan | yes | VERIFIED | https://www.khronos.org/adopters |
| webgpu | yes | VERIFIED (W3C patent policy) | https://www.w3.org/policies/patent-policy/ |
| linux-kernel | yes | VERIFIED | https://ubuntu.com/pricing/pro ; https://www.redhat.com/en/store/linux-platforms |

## METERS LIST (for the glossary)

| meter | vendor's name for it | products |
|---|---|---|
| GPU instance-hour (whole machine, per-second or per-minute billing) | "On-Demand" instance hour / VM hour / "Price/GPU/hr" | aws-ec2, google-compute-engine, azure-vms, coreweave, lambda-cloud |
| GPU-second (serverless) | "GPU Tasks" per sec (Modal); Serverless worker per second (RunPod) | modal, runpod |
| Pod GPU-hour | Pod price per hr, Secure Cloud vs Community Cloud | runpod |
| CPU core-second / memory GiB-second | "CPU" per core / sec; "Memory" per GiB / sec | modal |
| Spot / preemptible instance-hour | Spot price; Spot VM; Spot | aws-ec2, google-compute-engine, azure-vms, coreweave |
| Commitment | Savings Plan; Committed use discount (CUD); Reservation (1/3/5 year); Reserved capacity "up to 60%" | aws-ec2, google-compute-engine, azure-vms, coreweave |
| Capacity reservation | Capacity Blocks; 1-Click Clusters; Instant Clusters; Reserved Clusters | aws-ec2, lambda-cloud, runpod |
| Block / volume storage GB-month | gp3; pd-balanced; managed disk (P10); volume disk; network volume; filesystem; Volumes | aws-ec2, google-compute-engine, azure-vms, runpod, lambda-cloud, modal, coreweave |
| Internet egress per GB | Data Transfer Out; egress (free on RunPod, Lambda, CoreWeave) | aws-ec2, azure-vms, modal, google-compute-engine |
| Public IPv4 address-hour | public IPv4 address; Public IP per month | aws-ec2, coreweave |
| Control-plane cluster-hour | EKS cluster per hour; GKE cluster management fee; AKS Standard / LTS / Automatic tier | kubernetes |
| Per-GPU software subscription | NVIDIA AI Enterprise Subscription (per GPU-year), Perpetual, "Consumption / Pay as you go" per GPU-hour | cuda (also cudnn, tensorrt, nvidia-gpu-driver by link) |
| Named-user seat per month | Docker Pro / Team / Business per user/mo | docker |
| Plan fee + included credit | Starter / Team plan with monthly free credits | modal |
| Membership year | Apple Developer Program / Enterprise Program | core-ml, metal |
| Conformance / adopter fee | Khronos Adopter fee / subscription | opencl, vulkan |
| Support subscription per machine-year | Ubuntu Pro; RHEL subscription | linux-kernel |
| Support per named user per term | Intel Priority Support | sycl-oneapi |
| Licence (no meter) | Apache-2.0, MIT, BSD-3-Clause, GPL-2.0, NVIDIA EULA/SLA, W3C RF | all other L10-L13 pages |

## Errors fixed in review (lead)

1. runpod: the Pod rates were marked UNVERIFIED as to tier. The page's structured data shows they are **Secure Cloud**
   rates. I added a Community Cloud row (H100 SXM `$2.69 / hr` vs Secure `$4.39 / hr`, and 8 other GPUs), rewrote the
   Modifiers line, and fixed the table so the new row sits inside it.
2. azure-vms: the egress rate above the free 100 GB was UNVERIFIED. I added it from the Azure Retail Prices API
   (`$0.087 / GB` Microsoft-network routing, `$0.08 / GB` internet routing, plus higher tiers) and completed the S4
   alternative (`$5,054.01`).
3. aws-ec2: the Capacity Block price history had only the end points (`$31.464 -> $47.757`). I fetched the
   2026-03-08, 2026-06-11 and 2026-09-11 snapshots and added the steps: `$31.464 -> $34.608 -> $41.528 -> $47.757`.
   I also noted that the page's worked example still uses `$31.464`.
4. lambda-cloud: I added intermediate price history from the 2025-12-09 and 2026-06 snapshots (8x H100 `$2.99 -> $3.99 -> $4.59`).
5. compare page (my own draft): I corrected the EKS extended-support wording. 26 months is the total support window
   ("up to 26 months"), not the point where extended support starts.

**Spot checks against live pages (2 or more per researcher; all matched):**
- s1: AWS on-demand p5.48xlarge `$55.04`, p5.4xlarge `$6.88`, p5en `$63.296`, p6-b200 `$113.9328` (AWS feed); Capacity Block N. Virginia 8 x H100 `$47.757` and 1 x H100 `$5.970`; Azure NC40ads H100 v5 `$6.98`, spot `$1.56003`, 1-year reservation `$45,859`; EKS `$0.10` and `$0.60`.
- s2: Modal `$0.001192`, `$0.0000131` and `$0.00000222`; Lambda `$4.89`, `$4.59` and `$7.69`; CoreWeave `$64.56`, `$22.24` and "up to 60%"; RunPod `$5.89` and `$0.07`; Lambda 2025-12 history `$2.99` confirmed from the snapshot.
- s3: NVIDIA AI Enterprise `$4,500 / GPU` per year, `$22,500` perpetual, `$1 / hour / GPU` pay as you go.
- s4: Docker `$9`, `$15` and `$24`, and the company-size threshold quote.

**Scenario numbers:** I recomputed every number on the compare page with python3; all matched the researchers' figures.

## UNVERIFIED items remaining

- Google Compute Engine: all rates are SECONDARY (the Google page is JS-rendered; the Billing Catalog API needs a key). Internet egress rate, GPU quotas, and A3 Ultra (H200) and A4 (B200) US rates are UNVERIFIED.
- AWS: default GPU vCPU quotas, spot interruption notice, and 3-year No/All Upfront Savings Plan rates are UNVERIFIED. The S3 spot figure is a snapshot of a moving price.
- Azure: per-second vs per-minute billing for GPU sizes, quotas, H200 rows, and the meaning of AKS `FreeTierInfrastructureCost` are UNVERIFIED.
- CoreWeave: billing increment, so S1 assumes pro-rata billing.
- Lambda: filesystem $/GiB-month is not published.
- RunPod: active-worker (discounted) Serverless rate.
- NVIDIA: vGPU licence price, Business Critical support price, and the marketplace listings.
- Intel oneAPI Priority Support ($699 is SECONDARY). ROCm proprietary-component terms. Apple runtime licence text and fee waivers. Docker Build Cloud minutes and the $250 Cloud Sandboxes credit terms.
- Price history: "not checked" on most L10-L13 pages and on Google/Azure/EKS/GKE/AKS/Docker. archive.org refused many connections (curl exit 7 / HTTP 429). The clerk (h1) recorded digest changes, but no rates, for CoreWeave, GCP, AWS, GKE, AKS and Docker.

## Agents and cost

| agent | model | slice | cap | cost | turns | result |
|---|---|---|---|---|---|---|
| price-compute-s1 | Sonnet | aws-ec2, google-compute-engine, azure-vms, kubernetes | $3.50 | $2.01 | 131 | done |
| price-compute-s2 | Sonnet | modal, runpod, lambda-cloud, coreweave | $3.50 | $0.94 | 63 | done |
| price-compute-s3 | Sonnet | 14 NVIDIA / AMD / Intel pages | $3.00 | $0.96 | 91 | done |
| price-compute-s4 | Sonnet | 17 frameworks / API / OS / container pages | $3.00 | $0.87 | 76 | done |
| price-compute-h1 | Haiku | Wayback check of 12 paid pricing URLs | $0.80 | $0.08 | 118 | done; archive.org mostly unreachable, so no rates compared |
| lead (price-compute) | Opus | briefs, review, fixes, compare page, report | $8.00 | about $2.3 | - | - |

Researcher and clerk total: $4.86. No second Haiku clerk was started.

## Follow-ups

- Google Cloud: get Google-sourced A3/A3 Ultra/A4 rates and egress (a browser render or the Billing Catalog API with a key) to replace the SECONDARY mirror.
- Re-run Wayback for Modal/RunPod/Azure/EKS/GKE/AKS/Docker and the L10-L13 licence pages when archive.org is reachable. Pin the dates of the 2026 price rises on CoreWeave, Modal and Lambda (the 20260308 and 20260908 snapshots).
- Read GPU quota defaults (AWS P-instance vCPU quota, GCP GPU quota, Azure NC/ND family quota): they are the real gate on S3.
- CoreWeave billing increment and Spot terms; Lambda filesystem rate; RunPod active-worker rate.
- NVIDIA vGPU licence pricing; NVIDIA AI Enterprise marketplace listings (AWS/Azure/GCP).
- The researcher's temporary folder pricing/reports/_dl/ (raw downloads, helper scripts) can be deleted by the lead.
