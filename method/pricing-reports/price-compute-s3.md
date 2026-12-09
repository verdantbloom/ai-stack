# price-compute-s3 report (2026-12-08)

All 14 pages now have a "## Pricing" section and added sources. S1/S2 = n/a everywhere.
Price history: NOT CHECKED for any page. Wayback returned HTTP 429 and the CDX query returned `[]` (no indexed snapshots) for the AI Enterprise pricing URL.

| slug | pricing URL | evidence | S3 / S4 | meters (vendor name / function / headline rate) | UNVERIFIED |
|---|---|---|---|---|---|
| cuda | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing | VERIFIED | S3 = $4,500 / 12 = $375 (subscription, CALCULATED); or $1 x 720 h = $720 + CSP instance cost (CALCULATED). S4 = same | AI Enterprise subscription / licence+support per GPU / $4,500 per GPU-year (2 yr $9,000, 3 yr $13,500, 4 and 5 yr $18,000, perpetual $22,500 incl. 5 yr support; EDU/Inception 25%); cloud "Consumption / Pay as you go" / GPU-hour / $1 per GPU-hour + CSP instance; Private Offer = custom quote; Business Critical / TAM = no public price. CUDA EULA free; "only for use in systems with NVIDIA GPUs"; no stand-alone distribution | each marketplace page (AWS/Azure/GCP/OCI) not read; Business Critical price |
| cudnn | same + https://docs.nvidia.com/deeplearning/cudnn/latest/reference/eula.html | VERIFIED | n/a free; AI Ent S3 = $375 | none (backend SLA free; frontend Apache-2.0) | - |
| tensorrt | same + .../tensorrt/latest/reference/sla.html | VERIFIED (SLA); SECONDARY (GitHub Apache-2.0 parts) | n/a free | none | GitHub repo LICENSE not re-read |
| cublas | CUDA EULA | VERIFIED | n/a | none | - |
| nccl | https://raw.githubusercontent.com/NVIDIA/nccl/master/LICENSE.txt | VERIFIED | n/a | none. Licence is Apache-2 for most files + some BSD (brief said BSD-3) | - |
| nvidia-gpu-driver | https://www.nvidia.com/en-us/drivers/nvidia-license/ | VERIFIED | n/a; AI Ent S3 = $375 | none. Open modules MIT (dual MIT/GPLv2 when linked as kernel module). GeForce/Titan driver "not licensed for datacenter deployment"; no "commercial hosting services" | vGPU licence price and whether data-centre driver terms differ (vGPU docs index read only) |
| nvidia-container-toolkit | repo LICENSE | VERIFIED | n/a | none, Apache-2.0 | - |
| cutlass | repo LICENSE.txt | VERIFIED | n/a | none, BSD-3-Clause | - |
| triton-lang | repo LICENSE | VERIFIED | n/a | none, MIT | - |
| flashattention | repo LICENSE | VERIFIED | n/a | none, BSD-3-Clause | - |
| rocm | https://rocm.docs.amd.com/en/latest/about/license.html | VERIFIED | n/a | none, MIT repo licence; proprietary components on repo.radeon.com | proprietary terms; any AMD paid support |
| onednn | repo LICENSE | VERIFIED | n/a | none, Apache-2.0 | - |
| openvino | repo LICENSE | VERIFIED | n/a | none, Apache-2.0 | - |
| sycl-oneapi | https://www.intel.com/content/www/us/en/developer/tools/oneapi/commercial-base.html | SECONDARY (Intel pages gave HTTP 403; web-search summary) | n/a | Priority Support / named user per term / "starts at $699"; CDW 1-yr $678.99, 3-yr $1,163.99 | Intel page text, toolkit licence |

Notes: the NVIDIA licensing guide URL in the brief (`.../licensing-guide/latest/`) returned 404; working pages are `.../licensing-guide/pricing` and `.../licensing-guide/licensing/`. Pricing table read from raw HTML (no JS rendering).

## Follow-ups
- Retry Wayback for the AI Enterprise pricing/licensing pages once rate limit clears; also compare list prices with older guide versions.
- Read the AWS/Azure/GCP marketplace listings to confirm $1/GPU-hour and which components are included.
- Find vGPU licence price (NVIDIA vGPU licensing guide intro page) and Business Critical Support price.
- Read Intel oneAPI licence/priority-support page with a browser-like fetch; confirm $699.
- Check AMD for any paid ROCm support and the proprietary components' licence.
- Re-read tensorrt GitHub LICENSE and per-component ROCm licences.
