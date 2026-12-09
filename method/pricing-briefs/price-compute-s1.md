# Researcher brief: price-compute-s1 (Sonnet) - hyperscaler GPU compute + managed Kubernetes

Your agent name: price-compute-s1. Report: pricing/reports/price-compute-s1.md.
Your pages (4, heavy - do them in this order): aws-ec2, google-compute-engine, azure-vms, kubernetes.

Focus (what to capture):
- GPU instance per-hour prices for current GPU types: H100 (AWS p5.48xlarge, p5.4xlarge if listed; GCP a3-highgpu-1g/8g;
  Azure ND H100 v5), H200 (p5e/p5en, a3-ultragpu, ND H200 v5), B200/Blackwell (p6-b200, a4-highgpu, ND GB200/B200 if
  listed), L4/A10/T4 class (g6, g5, g4dn; g2-standard; NV A10 v5 / NCasT4_v3), A100 where still listed (p4d; a2;
  ND A100 v4). For each: on-demand, spot/preemptible, 1-year and 3-year reserved / savings plan / committed use
  (CUD), capacity blocks / calendar-mode / reservations.
- Billing granularity (AWS: per second with 60 s minimum for Linux; GCP: per second with 1 minute minimum; Azure:
  per second / per minute? - quote it), minimum commitments, what is billed when stopped (EBS/persistent disk/
  managed disk, public IPv4 address per hour), egress per GB to internet (first tier, free allowance), block
  storage per GB-month (gp3, pd-balanced/hyperdisk, Premium SSD/Standard SSD), spot interruption notice.
- Region: us-east-1 (N. Virginia), us-east1 / us-central1 for GCP (say which; H100 availability decides), East US.
- Rate-limit-like limits: GPU vCPU quotas (AWS "Running On-Demand P instances" vCPU quota), GCP GPU quota, Azure
  family vCPU quota; capacity block max duration; spot not available for some families.
- kubernetes: Kubernetes itself is Apache-2.0 (quote LICENSE). Paid managed control planes per cluster-hour:
  Amazon EKS (standard vs extended support), GKE (cluster management fee, free tier credit, Autopilot), AKS
  (Free / Standard / Premium tier). Give S3 = 720 h of one control plane for each.

Known pricing URLs (verify; follow links):
- https://aws.amazon.com/ec2/pricing/on-demand/  (dynamic page - if rates do not render, use
  https://aws.amazon.com/ec2/instance-types/p5/ and the AWS price list API:
  https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/us-east-1/index.json is huge - prefer
  https://aws.amazon.com/ec2/capacityblocks/pricing/ , https://aws.amazon.com/ec2/spot/pricing/ ,
  https://aws.amazon.com/savingsplans/compute-pricing/ ; third-party mirrors such as instances.vantage.sh may be
  used as SECONDARY only)
- https://aws.amazon.com/ebs/pricing/ , https://aws.amazon.com/ec2/pricing/on-demand/ (data transfer section),
  https://aws.amazon.com/vpc/pricing/ (public IPv4)
- https://cloud.google.com/compute/gpus-pricing , https://cloud.google.com/compute/vm-instance-pricing ,
  https://cloud.google.com/compute/disks-image-pricing , https://cloud.google.com/vpc/network-pricing ,
  https://cloud.google.com/compute/docs/instances/committed-use-discounts-overview
- https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/ (dynamic; the Azure Retail Prices API
  is public and allowed: https://prices.azure.com/api/retail/prices?$filter=armRegionName%20eq%20'eastus'%20and%20armSkuName%20eq%20'Standard_ND96isr_H100_v5'
  - count it as VERIFIED, vendor source), https://azure.microsoft.com/en-us/pricing/details/managed-disks/ ,
  https://azure.microsoft.com/en-us/pricing/details/bandwidth/
- https://aws.amazon.com/eks/pricing/ , https://cloud.google.com/kubernetes-engine/pricing ,
  https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/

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
