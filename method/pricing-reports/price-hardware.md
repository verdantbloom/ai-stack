# price-hardware: area report (L15 ISAs / machine code, L16 silicon and hardware), 2026-12-08

All 16 pages have a "## Pricing" section in the required format. The compare page is
wiki/ai-stack/compare/pricing-l15-l16.md: meters table, S1-S4 table with workings, fine print, and links to the hub
and glossary. A python3 check passed on every page: "## Pricing" comes before "## Sources", all six bold lines are
present, the "Checked 2026-12-08" line is present, "## Sources" is still the last section, and every non-empty line
of the pre-pass copy is still on the page (nothing deleted; every page grew).

## Coverage
| product | has Pricing | evidence quality | pricing URL |
|---|---|---|---|
| x86-64 | yes | VERIFIED (agreement exists; no price published) | https://ir.amd.com/financial-information/sec-filings/content/0001193125-09-236705/dex102.htm |
| arm64 | yes | VERIFIED terms; amounts and royalty UNVERIFIED | https://www.arm.com/products/licensing/arm-flexible-access |
| risc-v | yes | VERIFIED (membership fees re-checked by lead) | https://riscv.org/membership/ |
| ptx | yes | VERIFIED EULA scope; $0 inferred | https://docs.nvidia.com/cuda/eula/index.html |
| sass | yes | VERIFIED EULA scope; $0 inferred | https://docs.nvidia.com/cuda/eula/index.html |
| spir-v | yes | VERIFIED (Khronos fees re-checked by lead) | https://www.khronos.org/members/ , https://www.khronos.org/adopters |
| google-tpu | yes | VERIFIED (rates re-checked by lead) + VERIFIED-ARCHIVE history | https://cloud.google.com/tpu/pricing |
| aws-trainium | yes | VERIFIED Trn1 (re-checked); Trn2 on-demand SECONDARY | https://aws.amazon.com/ec2/instance-types/trn1/ , https://aws.amazon.com/ec2/capacityblocks/pricing/ |
| apple-silicon | yes | VERIFIED list prices (re-checked); 512 GB configuration SECONDARY | https://www.apple.com/shop/buy-mac/mac-studio |
| dgx-spark | yes | VERIFIED-ARCHIVE $3,999.00 (added by lead) + SECONDARY current price | https://marketplace.nvidia.com/en-us/developer/dgx-spark/ (times out live) |
| nvidia-h100 | yes | purchase SECONDARY; cloud VERIFIED (Lambda, RunPod, CoreWeave re-checked) | no vendor price; lambda.ai/pricing, runpod.io/pricing, coreweave.com/pricing |
| nvidia-blackwell | yes | purchase SECONDARY; cloud VERIFIED | same |
| nvidia-rubin | yes | SECONDARY only; vendor availability statement VERIFIED | https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ (no price) |
| amd-instinct | yes | SECONDARY only (purchase and cloud) | none published by AMD |
| intel-gaudi | yes | SECONDARY (2024 kit price); cloud and TDP UNVERIFIED | none (intel.com returned 403) |
| hbm | yes | SECONDARY (contract $/GB) | none (component sold under contract) |

## Meters list (for the glossary)
| meter | vendor's name for it | products |
|---|---|---|
| ISA / IP licence | "patent cross license"; "Arm Flexible Access" / "Arm Total Access"; architecture licence | x86-64, arm64 |
| per-chip royalty | royalty (not published) | arm64 |
| standards-body membership (per year, by size band) | "Premier / Strategic / Community" (RISC-V); "Promoter / Contributor / Associate / Academic" (Khronos) | risc-v, spir-v |
| trademark conformance fee | "Adopter fee" | spir-v (Khronos APIs) |
| SDK licence scope (no fee) | CUDA Toolkit EULA, "only for use in systems with NVIDIA GPUs" | ptx, sass |
| chip-hour | "per chip-hour" (on demand, DWS Flex-start, DWS Calendar Mode, 1Y/3Y CUD) | google-tpu |
| instance-hour (chips per instance fixed) | EC2 On-Demand, Reserved Instance "effective hourly", Capacity Block "Effective Hourly Rate PER INSTANCE (PER ACCELERATOR)" | aws-trainium, apple-silicon (EC2 Mac, 24-hour minimum) |
| GPU-hour | "PRICE/GPU/HR" (Lambda); per-second, Community vs Secure Cloud (RunPod) | nvidia-h100, nvidia-blackwell, amd-instinct (third-party) |
| node-hour (8-GPU or rack unit) | "On-Demand Price / Spot Price ... / Hour" (CoreWeave) | nvidia-h100, nvidia-blackwell |
| one-off unit purchase (machine, card, 8-accelerator kit, NVL72 rack) | list price / configure price; "contact sales" | apple-silicon, dgx-spark, intel-gaudi; no public price for nvidia-*, amd-instinct |
| contract price per GB | (analyst term) | hbm |
| electricity (your own meter) | power consumption / TDP (W) | every purchasable part |

## Scenarios (also on the compare page, all recomputed by the lead with python3)
S1 and S2 are n/a for the whole area, and S4 = S3. S3 is one accelerator for 720 hours. ISAs and HBM are n/a.
| product | S3(a) cheapest cloud x 720 | S3(b) owned, per month (36-month amortisation + power at $0.10/kWh) |
|---|---|---|
| H100 SXM | RunPod 2.69 x 720 = $1,936.80 | $744.84 to $1,161.51 (from SECONDARY) |
| B200 | RunPod 5.98 x 720 = $4,305.60 | $962.03 to $1,517.59 (from SECONDARY) |
| Vera Rubin | n/a | $2,314.81 + power (from SECONDARY) |
| MI300X / MI355X | $1,864.80 / $4,140.00 (from SECONDARY) | $331.78-$470.67 / $795.24-$934.13 |
| Gaudi 3 | UNVERIFIED | $434.03 + power UNVERIFIED |
| TPU v5e | 1.20 x 720 = $864.00 (1Y CUD $604.80) | n/a |
| Trainium trn1.2xlarge | 1.34 x 720 = $964.80 (1Y RI $568.80) | n/a |
| Mac Studio M5 Max / M5 Ultra 36/80 / 512 GB | n/a | $83.82 / $216.58 / $647.14 (512 GB from SECONDARY) |
| DGX Spark | n/a (A6000 comparator $784.80) | $128.36 at $3,999.00 (VERIFIED-ARCHIVE); $210.34 at $6,950 (SECONDARY) |

## Errors fixed in review
1. nvidia-h100 S3: Lambda's 8x per-GPU rate ($4.59, $3,304.80) had been used as a one-accelerator price. Replaced with the 1x rate $4.89, giving $3,520.80.
2. nvidia-blackwell S3: same mistake. $7.69 (8x) replaced with $7.99 (1x), giving $5,752.80.
3. google-tpu: the bold line read "**Modifiers (per chip-hour...):**", which does not match the required "**Modifiers:**". Fixed.
4. dgx-spark: the vendor list price was missing (the researcher had only SECONDARY figures). Added "$3,999.00" from the NVIDIA marketplace Wayback snapshot of 2025-11-13 (VERIFIED-ARCHIVE). The live page times out.
5. Price history was "not checked" on every page. I filled it from the clerk's CDX work and my own reads of the snapshots:
   - Lambda H100 SXM 1x went from $3.29 to $4.89, 8x from $2.99 to $4.59, and H100 PCIe from $2.49 to $3.79. B200 8x went from $4.99 to $7.69.
   - CoreWeave HGX H100 went from $49.24 to $64.56, H200 from $50.44 to $65.12, and GB200 NVL72 from $42.00 to $55.08.
   - TPU rates were unchanged. The "$300 in free credits" line is gone.
   - Trn1 had no change. Khronos had no change. The RISC-V FAQ line changed.
   - Arm has no snapshots.
   - The clerk had marked the Khronos "$4,000" line as possibly changed. It is the same "$4,000+ per year" in both snapshots (an extraction artifact), so no change.

Spot re-checks against the live pages (all matched):
- s2: TPU v5e $1.20, Trillium $2.70, Ironwood $12.00, v5p $4.20; trn1.2xlarge $1.34; Mac Studio $2,499.00 and $6,799.00; RISC-V $250,000; Khronos $90,000.
- s1: RunPod H100 $2.69 and B200 $5.98; Lambda H100 $4.89/$4.79/$4.69; CoreWeave $64.56, $22.24 and $115.04.

## UNVERIFIED items remaining
- Current NVIDIA marketplace price of DGX Spark (live page times out from here; $6,950 is SECONDARY).
- Purchase prices of every data-centre accelerator (H100, B200, Rubin, MI300X/MI355X, Gaudi 3): no vendor list price; SECONDARY, partly from search snippets.
- AMD Instinct cloud rates: aggregator only. Azure ND MI300X v5 was not read.
- AWS p5, Google and Azure GPU rates were not read, so the H100/B200 cloud comparisons rest on Lambda, RunPod and CoreWeave only.
- Trn2 and Trn3 on-demand rates (Trn2 on-demand is SECONDARY via vantage.sh; only Capacity Block rates are VERIFIED).
- Capacity Block rate changes over the year are not mapped to instance types.
- Arm licence fees and royalty per chip. Arm's own filings were not read.
- TPU Spot rates (the page says they are dynamic and prints no number).
- EC2 Mac hourly rate.
- Gaudi 3 TDP and Gaudi cloud rates.
- Rubin power.
- Export-control rule text: Federal Register 2026-00789 was read only via summaries.
- JEDEC standard access: jedec.org returned 403.

## Agents and cost
| agent | model | cap | cost | turns | result |
|---|---|---|---|---|---|
| price-hardware-s1 (7 L16 purchasable pages) | Sonnet | $3.50 | $0.93 | 60 | done; 2 S3 errors fixed by lead |
| price-hardware-s2 (6 ISAs + TPU, Trainium, Apple) | Sonnet | $3.50 | $1.02 | 77 | done; 1 format error fixed |
| price-hardware-h1 (Wayback for 15 URLs) | Haiku | $0.80 | $0.28 | 62 | done; changed rows mapped by lead |
| lead (price-hardware) | Opus | $8.00 | about $1.95 at report time | - | review, fixes, compare page, report |
Quota used: 2 of 2 Sonnet researchers and 1 of 2 Haiku clerks. Total for the area is about $4.2.

## Follow-ups
- Read Arm's 20-F for royalty disclosures and replace the UNVERIFIED arm64 rows.
- Add AWS p5/p6 (per-GPU = instance / 8) and Azure ND H100 v5 / ND MI300X v5 rates as a third and fourth cloud.
- Map the changes on the Capacity Blocks page (Dec 2025 vs Dec 2026) to instance types.
- Retry the NVIDIA marketplace from another network for the live DGX Spark price.
- Look for a Gaudi 3 TDP and an Intel Tiber AI Cloud rate.
- Look for Rubin power and any early cloud rates once listed.
- Re-run the Lambda and CoreWeave history quarterly. Cloud GPU-hours rose 31-54% in 12 months, which moves every break-even.
