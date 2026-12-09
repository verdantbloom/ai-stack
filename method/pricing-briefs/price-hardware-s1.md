# Researcher brief: price-hardware-s1 (Sonnet) - L16 purchasable accelerators and memory

You are researcher "price-hardware-s1" under area lead price-hardware. Read context/taxonomy.md and
context/page-format.md first (briefly). Edit ONLY these 7 pages in wiki/ai-stack/products/:
nvidia-h100, nvidia-blackwell, nvidia-rubin, dgx-spark, amd-instinct, intel-gaudi, hbm.
Do not start agents. Write each page's "## Pricing" section with the Edit tool AS SOON AS that product is
researched (do not batch to the end - your budget can run out). Order: dgx-spark, nvidia-h100,
nvidia-blackwell, amd-instinct, intel-gaudi, nvidia-rubin, hbm.

## Area focus (L16 silicon)
- List/MSRP only where the VENDOR publishes it (DGX Spark has a vendor price on NVIDIA's marketplace / product
  page; check for any vendor-published accelerator kit price). Where there is no public list price write
  "no public list price" and give clearly labelled SECONDARY street/reseller/analyst estimates with source and
  date, never as fact. Never guess a price.
- For each purchasable part give 2-3 cloud-hour equivalents: per-GPU-hour on-demand from clouds that have pages
  in this wiki (aws-ec2, google-compute-engine, azure-vms, coreweave, lambda-cloud, runpod). Read the rate on the
  cloud's own pricing page today (VERIFIED), e.g. https://lambda.ai/pricing , https://www.runpod.io/pricing ,
  https://www.coreweave.com/pricing , https://aws.amazon.com/ec2/pricing/on-demand/ (p5 = 8x H100; per-GPU =
  instance rate / 8, CALCULATED), https://cloud.google.com/compute/gpus-pricing . Then a CALCULATED break-even:
  purchase price / cloud hourly rate = hours (label "CALCULATED from SECONDARY" if the purchase price is SECONDARY).
- Other costs that act like prices: power draw (W, from the vendor spec page) and electricity per month at
  USD 0.10/kWh CALCULATED (W/1000 x 720 h x 0.10); cooling (liquid required?); export controls (US BIS rules,
  quote a source); allocation/lead times (SECONDARY); minimum purchasable system (single card, 8-GPU server,
  NVL72 rack - say which).
- HBM: it is a component sold by SK hynix, Samsung, Micron under contract; no public list price. Give SECONDARY
  contract-price estimates (e.g. TrendForce) with source and date, JEDEC standard access (JESD238 etc. - is the
  standard free to download?), and the share of accelerator cost if a SECONDARY source states it.
- Rubin: if not yet shipping, say "not yet priced" with the vendor's availability statement quoted, plus any
  cloud pre-announcements (SECONDARY).
- AMD Instinct / Intel Gaudi: Intel published a Gaudi 3 kit price in 2024 (verify whether still on an Intel page
  today; otherwise SECONDARY). Cloud availability of MI300X/MI325X (e.g. runpod, azure ND MI300X v5).

## Scenarios (this area)
S1 and S2 = n/a (no tokens at this layer). S3 = one accelerator for 720 hours: (a) cheapest VERIFIED cloud
per-GPU-hour x 720; (b) owned: purchase price / 36 months + electricity (W/1000 x 720 x 0.10). Show formula and
rates; label CALCULATED (or "CALCULATED from SECONDARY"). S4 = "= S3" (no seats at this layer). For the purchase
price of a GPU that is only sold in 8-GPU servers, use a SECONDARY per-GPU estimate and say so.

## Section format (exact; from the shared rules)
## Pricing
Checked 2026-12-08 · pricing page: <url>
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
then the six bold lines: **Modifiers:** **Free tier and credits:** **Tier gates:** **Limits that act like prices:**
**Idle / hidden costs:** **Price history (last 12 months):**  For Price history: the lead's clerk checks Wayback for
the main URLs; if you have no time write "not checked". Insert before "## Sources"; append your sources there.
Never delete existing content.

## Fetching
If WebFetch fails, try `curl -sL -A "Mozilla/5.0" <url>`, then the docs page, then the newest Wayback snapshot
(label VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED. Quote rates word for word with URL + date.

## Deliverables
1. The Pricing section on each of the 7 pages.
2. pricing/reports/price-hardware-s1.md: per product: pricing URL, S1-S4 with formulas, meters list
   (meter | vendor's name | product), UNVERIFIED items, Follow-ups. Write it early and extend it.
