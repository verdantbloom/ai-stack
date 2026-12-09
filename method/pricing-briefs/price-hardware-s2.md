# Researcher brief: price-hardware-s2 (Sonnet) - L15 ISAs + cloud-only chips + Apple

You are researcher "price-hardware-s2" under area lead price-hardware. Read context/taxonomy.md and
context/page-format.md first (briefly). Edit ONLY these 9 pages in wiki/ai-stack/products/:
x86-64, arm64, risc-v, ptx, sass, spir-v, google-tpu, aws-trainium, apple-silicon.
Do not start agents. Write each page's "## Pricing" section with the Edit tool AS SOON AS that product is
researched (do not batch). Order: google-tpu, aws-trainium, apple-silicon, then the six ISAs (short sections).

## Area focus
L15 - the price of an ISA is its LICENCE. Keep each short and exact.
- x86-64: who may implement it and under what agreement (Intel-AMD cross-licence; quote a public filing such
  as the 2009 settlement / SEC exhibit if found; otherwise SECONDARY). No public price.
- arm64: architecture licence vs core licence, upfront fee plus per-chip royalty. Arm Flexible Access / Total
  Access public terms and fees where published (https://www.arm.com/products/licensing/arm-flexible-access).
  Royalty figures only from Arm's own filings (SEC 20-F / 6-K, investor pages), otherwise SECONDARY.
- risc-v: open standard, free ISA (specs licence - quote it); RISC-V International membership fee tiers
  (https://riscv.org/members/ or /membership/ - quote the tiers and fees); cores are licensed by vendors
  (SiFive etc., contact sales).
- ptx and sass: NVIDIA-proprietary, come with CUDA Toolkit, free of charge under the CUDA EULA, licensed for
  use with NVIDIA hardware - quote the EULA clause (https://docs.nvidia.com/cuda/eula/index.html). SASS is
  not publicly documented beyond the instruction list in the CUDA binary utilities docs.
- spir-v: Khronos open standard, royalty-free; quote the spec licence and Khronos membership / Adopter
  Programme fees if public (https://www.khronos.org/members/ , https://www.khronos.org/adopters).
For L15 pages the table can have one or two rows (meter = "licence"/"membership"), and the six bold lines can be
one line each ("n/a - open specification" etc.). S1-S4 = n/a for ISAs.

L16 cloud-only chips: give the cloud per-hour price of the SMALLEST instance/slice that contains them
(VERIFIED from the cloud's pricing page) and the per-chip-hour CALCULATED.
- google-tpu: https://cloud.google.com/tpu/pricing - per chip-hour by version (v5e, v5p, v6e Trillium,
  Ironwood/v7 if listed), us-central/us-east region, on-demand vs 1-yr/3-yr CUD vs spot. Note: TPU VMs bill
  while they exist (idle billing) - quote the docs.
- aws-trainium: https://aws.amazon.com/ec2/pricing/on-demand/ and https://aws.amazon.com/ec2/instance-types/trn1/
  , /trn2/ - trn1.2xlarge (1 Trainium chip) us-east-1 on-demand hourly; trn2 sizes; per-chip-hour CALCULATED;
  Savings Plans / Capacity Blocks for ML (https://aws.amazon.com/ec2/capacityblocks/pricing/). If the AWS
  pricing page is JS-rendered, use the public pricing JSON/CSV or the instance-type page; label accordingly.
- apple-silicon: vendor list prices on apple.com/us (Mac Studio, Mac mini, MacBook Pro) up to the configuration
  with the MAXIMUM unified memory - quote the configure price for that, plus base price. Power (max W from
  Apple's power-consumption support page) and electricity at USD 0.10/kWh. No cloud equivalent in this wiki
  except AWS EC2 mac instances (mac2-m2pro etc. - dedicated host, 24-hour minimum allocation; quote it).

## Scenarios
S1, S2 = n/a. S3 = one accelerator for 720 hours: TPU/Trainium = per-chip-hour x 720 (cheapest verified
on-demand; also show CUD/spot if verified), CALCULATED. Apple: owned = list price / 36 months + electricity
(max W/1000 x 720 x 0.10); also the EC2 mac dedicated host x 720 if verified. S4 = "= S3". ISAs: n/a.

## Section format (exact; from the shared rules)
## Pricing
Checked 2026-12-08 · pricing page: <url>
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
then the six bold lines: **Modifiers:** **Free tier and credits:** **Tier gates:** **Limits that act like prices:**
**Idle / hidden costs:** **Price history (last 12 months):**  For Price history: the lead's clerk checks Wayback;
if you have no time write "not checked". Insert before "## Sources"; append your sources there. Never delete
existing content. Free/open software: say so with the licence.

## Fetching
If WebFetch fails, try `curl -sL -A "Mozilla/5.0" <url>`, then the docs page, then the newest Wayback snapshot
(label VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED. Quote rates word for word with URL + date.

## Deliverables
1. The Pricing section on each of the 9 pages.
2. pricing/reports/price-hardware-s2.md: per product: pricing URL, S1-S4 with formulas, meters list
   (meter | vendor's name | product), UNVERIFIED items, Follow-ups. Write it early and extend it.
