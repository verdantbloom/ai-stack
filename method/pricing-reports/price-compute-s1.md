# price-compute-s1 report (2026-12-08)

Pages edited: aws-ec2, google-compute-engine, azure-vms, kubernetes (each got a `## Pricing` section before `## Sources`; sources appended). Region: AWS us-east-1; GCP us-central1 (H100 listed there; us-east4 within 0.1%); Azure eastus. USD list price.

## aws-ec2
- Pricing URL: https://aws.amazon.com/ec2/pricing/on-demand/ (rates read from AWS's own page data feed b0.p.awsstatic.com, plus spot.json, Savings Plan price file, capacity-blocks page, EBS/VPC pages)
- Evidence: VERIFIED (vendor feeds). Capacity Block B200/B300 region mapping UNVERIFIED.
- Meters: instance-hour (per second, 60 s minimum) | GPU machine time | p5.48xlarge `$55.04/h` (8 x H100 = `$6.88/GPU-h`); p5.4xlarge (1 x H100) `$6.88/h`; p5en.48xlarge `$63.296/h`; p6-b200.48xlarge `$113.9328/h`; p6-b300.48xlarge `$142.416/h`; p4d.24xlarge `$21.957642/h`; p5e not in us-east-1 feed.
- Spot (snapshot): p5.48xlarge `$20.0015/h`, p5.4xlarge `$4.6722/h`. Capacity Block p5.48xlarge `$47.757/h` (`$5.970`/GPU). Compute Savings Plan p5.48xlarge: 1y No Upfront `$43.344`, 1y Partial `$41.28`, 1y All `$40.4544`, 3y Partial `$37.4272` per h.
- Hidden: gp3 `$0.08/GB-month`; public IPv4 `$0.005/h` (idle too); egress first 100 GB/month free then `$0.09/GB`.
- S1: p5.4xlarge `6.88 x 600/3600 = $1.1467` (p5.48xlarge `$9.173`, 8 GPUs). S3: OD `6.88 x 720 = $4,953.60`; spot `4.6722 x 720 = $3,363.98`; 1y SP NoUpfront `43.344/8 x 720 = $3,900.96`; Capacity Block `5.970 x 720 = $4,298.40`. S4: `4,953.60 + 8.00 + 0 + 3.60 = $4,965.20` (`$4,974.20` if the free 100 GB is used up). S2 n/a.
- Price history: Capacity Block p5.48xlarge `$31.464` (Wayback 2025-12-24) -> `$47.757` today (+51.8%); date of change not pinned.
- UNVERIFIED: GPU vCPU quotas, spot interruption notice length, 3y No/All Upfront SP rates, p5.4xlarge SP rate (proportional estimate used and labelled).

## google-compute-engine
- Pricing URL: https://cloud.google.com/compute/gpus-pricing (rates are script-rendered; none in static HTML)
- Evidence: SECONDARY (gcloud-compute.com mirror of Google SKUs, "Last Update Sun Dec 6 2026") for all rates; VERIFIED only the billing quote (1 minute minimum, then 1 second increments).
- Meters: VM-hour | GPU machine time | a3-highgpu-1g `$11.0612/h`; a3-highgpu-8g `$88.49/h` (`$11.0613/GPU-h`); spot `$6.5876` / `$52.7005`; CUD 1y `$5,601.26/mo`, 3y `$3,546.37/mo` (1g); a2-highgpu-1g `$3.6734/h`; g2-standard-4 `$0.7068/h`; pd-balanced `$0.10/GB-month`.
- S1 `11.0612 x 600/3600 = $1.8435`. S3 OD `$7,964.06`; spot `$4,743.07`; 1y CUD `$5,601.26`; 3y CUD `$3,546.37`. S4 `7,964.06 + 10.00 = $7,974.06` + egress (rate not retrieved).
- UNVERIFIED: internet egress rate, GPU quota, a3-ultragpu (H200) and a4 (B200) US rates, disk rate from vendor, price history.

## azure-vms
- Pricing URL: https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/ (script-rendered); data from the public Azure Retail Prices API (vendor).
- Evidence: VERIFIED (API); hourly equivalents of reservations CALCULATED (term price / term hours).
- Meters: VM-hour | GPU machine time | ND96isr_H100_v5 `$98.32/h` (`$12.29/GPU-h`); ND96is_H100_v5 `$88.488/h`; NC40ads_H100_v5 (1 GPU) `$6.98/h`; spot ND96isr `$18.169536`, NC40ads `$1.56003`; reservations NC40ads 1y `$45,859`, 3y `$100,889`; ND96isr 1y `$551,221`, 3y `$1,134,310`, 5y `$1,722,566`; P10 128 GiB disk `$19.71/month`; GB200 ND128isr_NDR_GB200_v6 `$108.16/h`.
- S1 `6.98 x 600/3600 = $1.1633` (ND96isr `$16.387`). S3 OD `$5,025.60`; spot `$1,123.22`; 1y `$3,769.23`; 3y `$2,764.09`. S4 `5,025.60 + 19.71 + 0 (inside 100 GB free egress) = $5,045.31`.
- Price history: OD rows effective 2023-12-01 / 2024-03-01 (no change in last 12 months); spot rows re-dated 2026-01-01, 2026-07-01, 2026-12-01.
- UNVERIFIED: per-second billing quote, egress rate above 100 GB, quotas, H200/B200 rows (none returned by my filter).

## kubernetes
- Pricing URLs: EKS, GKE, AKS pricing pages (+ Retail Prices API for AKS).
- Evidence: VERIFIED. Licence: Apache License Version 2.0 (LICENSE file).
- Meters: EKS `$0.10/cluster-h` standard, `$0.60` extended support; GKE `$0.10/cluster-h` (1 s increments) with `$74.40`/month free credit per billing account (zonal/Autopilot only); AKS Free (no SLA), Standard `$0.1/h`, Long Term Support `$0.6/h`, Automatic hosted control plane `$0.16/h`, unexplained `FreeTierInfrastructureCost` `$0.05/h` (effective 2026-10-01).
- S3 (720 h): EKS `$72.00` / extended `$432.00`; GKE `$72.00` (first zonal cluster `$0.00` after credit); AKS Free `$0.00`, Standard `$72.00`, LTS `$432.00`, Automatic `$115.20`. S1/S2/S4 n/a.
- UNVERIFIED: what the AKS `FreeTierInfrastructureCost` meter charges; EKS/GKE price history; GKE extended-channel fee.

## Follow-ups
- AWS: read the vCPU quota defaults and spot interruption docs; pin the Capacity Block price change date with the 2026-03 and 2026-09 Wayback snapshots; fetch EKS Auto Mode pricing.
- GCP: get Google-sourced rates (Cloud Billing Catalog API needs an API key; the pricing page needs a JS browser) to replace the SECONDARY mirror numbers; read egress and A3 Ultra / A4 prices; Flex-start / future reservations pricing.
- Azure: confirm per-second billing quote; read egress rate; query H200 (ND H200 v5) with a broader filter.
- The temporary download folder `pricing/reports/_dl/` holds raw downloads and small helper scripts from this run; it can be deleted.
