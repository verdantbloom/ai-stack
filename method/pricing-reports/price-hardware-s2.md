# price-hardware-s2 report (2026-12-08)

All 9 pages have a "## Pricing" section.

## Meters (meter | vendor's name | product)
- chip-hour on demand / Flex-start / Calendar / 1Y / 3Y CUD | "Cloud TPU Version (per chip-hour)" | google-tpu
- instance-hour (trn1.2xlarge 1 chip), RI effective hourly, Capacity Block effective hourly per instance/accelerator | EC2 on-demand price per hour | aws-trainium
- one-off purchase; watts (electricity) | Apple list price; Apple power consumption page | apple-silicon
- licence / membership / adopter fee | cross licence; membership; Adopter fee | x86-64, arm64, risc-v, spir-v; CUDA EULA scope | ptx, sass

## Per product
- google-tpu: https://cloud.google.com/tpu/pricing (VERIFIED, table embedded in page source). S3 = per chip x 720: v5e 1.20x720=$864.00; Trillium 2.70x720=$1,944.00; v5p 4.20x720=$3,024.00; Ironwood 12.00x720=$8,640.00; 1Y CUD v5e 0.84x720=$604.80. S1,S2=n/a; S4=S3.
- aws-trainium: https://aws.amazon.com/ec2/instance-types/trn1/ and /ec2/capacityblocks/pricing/. S3: trn1.2xlarge 1.34x720=$964.80; RI 1yr 0.79x720=$568.80; 3yr 0.4744x720=$341.57; Trn2 (SECONDARY 103.157/16=6.447/chip) x720=$4,641.84; Trn2 Capacity Block 2.235x720=$1,609.20.
- apple-silicon: https://www.apple.com/shop/buy-mac/mac-studio. S3 owned: M5 Max base 2499/36=69.42 + 200W: 0.2x720x0.10=14.40 -> $83.82/mo; M5 Ultra 36/80 6799/36=188.86 + 385W 27.72 -> $216.58; 512GB 22,299 (SECONDARY)/36=619.42+27.72 -> $647.14.
- ISAs (x86-64, arm64, risc-v, ptx, sass, spir-v): S1-S4 n/a. URLs in each page's Pricing section.

## UNVERIFIED
- Trn2 on-demand on any AWS page (only SECONDARY instances.vantage.sh $103.157/h for trn2.48xlarge, region not stated); trn2.3xlarge on-demand; Trn3 on-demand.
- TPU Spot rates (page says dynamic, no number); TPU free credits.
- Mac Studio 512GB configure price (SECONDARY MacRumors $15,500 upgrade, $22,299); Apple's own option deltas load dynamically. A Tom's Hardware headline "apple pulls 512 mac studio upgrade option" was seen but not read.
- EC2 mac dedicated-host hourly rate (only 24-hour minimum terms VERIFIED).
- Arm architecture-licence fee, royalty per chip, Flexible Access amounts (page has terms only; secondary figures conflict).
- SiFive etc. core licence prices (contact sales).
- ptx/sass: "$0" inferred; EULA has no fee clause.
- Price history: not checked for any page.

## Follow-ups
- Read Tom's Hardware 512GB headline; check Apple page once memory deltas visible.
- Fetch AWS pricing JSON/Calculator for trn2 on-demand and mac2 dedicated host rates.
- Pull Arm 20-F royalty rate and Flexible Access FAQ figures.
- Wayback check on cloud.google.com/tpu/pricing, capacityblocks pricing, riscv.org/membership, khronos adopters.
