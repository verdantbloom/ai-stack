# price-hardware-s1 report (2026-12-08)

All 7 pages have a "## Pricing" section inserted before "## Sources": dgx-spark, nvidia-h100, nvidia-blackwell, amd-instinct, intel-gaudi, nvidia-rubin, hbm.

## Per product
| product | pricing URL | purchase price status | S3 owned vs cloud (per month, 720 h) |
|---|---|---|---|
| dgx-spark | NVIDIA marketplace (did not load by curl) | SECONDARY: 128 GB $6,950 (STH 2026-10-03), 64 GB $4,999; was $3,999 at launch | owned $6,950/36 + 0.24x720x0.10 = $193.06 + $17.28 = $210.34; cloud comparator Lambda A6000 $1.09 x 720 = $784.80 |
| nvidia-h100 | lambda.ai/pricing, runpod.io/pricing, coreweave.com/pricing | no list; SECONDARY $25k to $40k | cloud RunPod $2.69 x 720 = $1,936.80; Lambda $4.59 x 720 = $3,304.80; owned $744.84 to $1,161.51 |
| nvidia-blackwell | same | no list; SECONDARY B200 $30k to $50k; server $68.8k to $70.3k per GPU | cloud RunPod $5.98 x 720 = $4,305.60; Lambda $7.69 x 720 = $5,536.80; owned $962.03 to $2,080.62 |
| amd-instinct | none (AMD publishes no list) | SECONDARY MI300X $10-15k, MI355X $25-30k | MI300X cloud (SECONDARY) $2.59 x 720 = $1,864.80 vs owned $331.78 to $470.67; MI355X $4,140.00 vs $795.24 to $934.13 |
| intel-gaudi | none found on Intel page (403) | SECONDARY: $125,000 per 8-accelerator kit (2024), $15,625 per chip | cloud UNVERIFIED; owned $434.03 + electricity (TDP unknown) |
| nvidia-rubin | https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ | not priced by vendor; SECONDARY rack $5M-$7M ($6M BofA) = $83,333 per GPU | cloud n/a; owned $2,314.81 before power |
| hbm | none | SECONDARY $17-18/GB (HBM3E), $31-32/GB (HBM4); JEDEC free with registration | n/a |

S1 and S2 = n/a for all (no tokens). S4 = S3.

## Meters (meter | vendor's name | product)
- GPU-hour on demand | "PRICE/GPU/HR" | Lambda
- GPU-hour per second | "billed per second", Community/Secure Cloud | RunPod
- node-hour (8 GPUs) on-demand and spot | "On-Demand Price / Spot Price ... / Hour" | CoreWeave
- one-off unit purchase | none published | all silicon
- $/GB contract | n/a (analyst term) | HBM

## Key VERIFIED rates (2026-12-08)
Lambda: H100 SXM $4.89 to $4.59 (1x to 8x), H100 PCIe $3.79, B200 $7.99 to $7.69, GH200 $2.59, A6000 $1.09. RunPod: H100 SXM $2.69 community / $4.39 secure; H100 PCIe $1.99/$2.89; H200 $3.59/$5.29; B200 $5.98/$8.99; H100 NVL $2.59/$3.19. CoreWeave per node: HGX H100 $64.56 (spot $22.24), H200 $65.12 (spot $23.68), B200 $115.04 (spot $40.08), B300 $150.40 (spot $43.20), GB200 NVL72 $55.08 (4-GPU unit), GB300 NVL72 contact sales, GH200 $6.50.

## UNVERIFIED
- Live NVIDIA marketplace price for DGX Spark (page timed out / curl error 92).
- AWS p5, Google, Azure GPU rates (not read); Azure ND MI300X v5; Intel Tiber AI Cloud Gaudi rate; Gaudi 3 TDP; Rubin power.
- Lambda GPU-count to price mapping (1x/2x/4x/8x) inferred from table order.
- All purchase prices are SECONDARY and came from search summaries/snippets, not full pages.
- jedec.org (403); BIS rule text read only via summaries.
- Price history: Wayback not checked for any page.

## Follow-ups
- Read the NVIDIA marketplace page in a browser for the live DGX Spark price.
- Read AWS EC2 p5, GCP and Azure GPU rates and add a third VERIFIED cloud for H100/B200.
- Check Intel Tiber AI Cloud for Gaudi 3 rate and Intel's page for kit price.
- Fetch the full BIS Federal Register rule (2026-00789) and quote thresholds.
- Fetch the TrendForce/Epoch pages to replace search-summary figures.
