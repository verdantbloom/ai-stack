# price-compute-s2 report (2026-12-08)

Pages edited (all four got a "## Pricing" section before "## Sources"): modal, runpod, lambda-cloud, coreweave. S2 = n/a for all (GPU rental, no tokens).

## modal
- Pricing URL: https://modal.com/pricing. Evidence: VERIFIED (current page); price history VERIFIED-ARCHIVE (2025-12-07 snapshot only).
- Meters (vendor name | function | headline rate): "GPU Tasks" Nvidia H100 SXM5 | GPU time incl. load + 60 s default idle keep-alive | `$0.001192 / sec` (H200 $0.001386, B200 $0.002081, B300 $0.002497). CPU | physical core (2 vCPU) used, min 0.125 | `$0.0000131 / core / sec`. Memory | GiB used, min 128 MiB | `$0.00000222 / GiB / sec`. Sandboxes | non-preemptible 3x CPU/mem | `$0.00003942 / core / sec`, `$0.00000667 / GiB / sec`. Volumes `$0.09 / GiB / mo` (1 TiB free). Egress `$0.04 / GiB` (1/10/100 TiB free on Starter/Team/Enterprise). Region multiplier 1.15-1.75x; non-preemptible 3x. Plans: Starter $0 + compute ($30/mo credit), Team $250 + compute ($100/mo credit), Enterprise custom.
- S1 (600 s H100): 600 × 0.001192 = `$0.7152` GPU; + min CPU 0.125 × 600 × 0.0000131 = $0.000983; + min memory 0.125 GiB × 600 × 0.00000222 = $0.000167; total ≈ `$0.7164` CALCULATED.
- S3 on-demand: 720 h × 3600 = 2,592,000 s × 0.001192 = `$3,089.66` CALCULATED (= $4.2912 / h; GPU only, assumes it never idles out). Spot: n/a (no discount tier; Functions are preemptible at list price). 1-year: n/a (not published; Enterprise "volume-based discounts" = contact sales).
- S4: 3,089.66 + 100 GB volume (inside 1 TiB free, $0) + 100 GB egress (inside 1 TiB free on Starter, $0) = `$3,089.66` CALCULATED, before the $30 Starter credit.
- History: H100 $0.001097 / sec on 2025-12-07 → $0.001192 now (+8.7%); B200 +19.9%; A10 -10.1%. Other Wayback timestamps not fetched; CDX endpoint failed (curl exit 7).
- UNVERIFIED: none on the pricing page. Sandbox GPU rate just says "See standard pricing".

## runpod
- Pricing URL: https://www.runpod.io/pricing (+ docs.runpod.io/pods/pricing, /serverless/pricing). Evidence: VERIFIED. History: VERIFIED-ARCHIVE snapshot 2025-12-07 loaded but GPU rates JS-rendered, so only storage compared (unchanged).
- Meters: Pod GPU-hour (H100 SXM `$4.39 / hr`, H200 $5.29, B200 $8.99, B300 $9.29, H100 PCIe $2.89), billed per second | Serverless GPU-hour (H100 `$5.89 / hr`; cold start + execution + idle timeout [default 5 s] billed; scaled-down worker not billed) | Instant Clusters H100 SXM `$4.79 / GPU / hr` (no commitments, up to 64 GPUs) | container disk `$0.10`, volume disk `$0.10` running / `$0.20` stopped, network volume `$0.07` (<1 TB) / `$0.05` per GB / mo | egress/ingress free | Reserved Clusters "Contact sales" | savings plans deprecated.
- S1 (600 s H100): serverless 600 × 5.89 / 3600 = `$0.9817`; Pod SXM 600 × 4.39 / 3600 = `$0.7317` (pod: add start-up time; serverless: add cold start) CALCULATED.
- S3: Pod H100 SXM 720 × 4.39 = `$3,160.80`; serverless (flex rate, always on) 720 × 5.89 = `$4,240.80`; spot: n/a (none on page); 1-year: n/a (savings plans deprecated; reserved = contact sales).
- S4: Pod 3,160.80 + network volume 100 GB × $0.07 = $7.00 + egress 100 GB × $0 = `$3,167.80` CALCULATED.
- UNVERIFIED: whether the Pods table rates are Community or Secure Cloud (tabs exist, one price shown); Active-worker rate (docs: "Discounts available through sales inquiry").

## lambda-cloud
- Pricing URL: https://lambda.ai/pricing (and /service/gpu-cloud; banner says Lambda moved to lambda.com, same content). Evidence: VERIFIED; filesystem rate UNVERIFIED; history VERIFIED-ARCHIVE (2025-11-12 snapshot).
- Meters: GPU-hour per instance, "bills in one-minute increments" | VM time while running, idle or not | H100 SXM `$4.89` (1x), $4.79 (2x), $4.69 (4x), `$4.59` (8x HGX) per GPU / hr; H100 PCIe $3.79; B200 $7.99 (1x) to $7.69 (8x); A100 40 GB $1.99 | 1-Click Clusters, H100: 16 GPUs $6.16, 64 $5.85, 256 $5.54 per GPU / hr (2 weeks - 1 year; weekly billing), 1 year+ contact sales | filesystem per GiB-month in 1-hour increments (rate not published; docs' $0.20 is "for example purposes") | egress/ingress free.
- S1 (10 min, 1x H100 SXM, 1-minute increments): 10 × 4.89 / 60 = `$0.815` CALCULATED.
- S3: 1x H100 SXM 720 × 4.89 = `$3,520.80`; 8x HGX node 720 × 4.59 × 8 = `$26,438.40` (= $3,304.80 per GPU); spot: n/a; "1-year": n/a at a published price (1CC 2-week-to-1-year H100 16 GPUs 720 × 6.16 = $4,435.20 per GPU, which is above on-demand; 1 year+ contact sales).
- S4: 3,520.80 + 100 GB filesystem (rate UNVERIFIED; at the docs' example $0.20/GiB-mo it would be $20, not a real quote) + egress $0 = `$3,520.80 + storage` CALCULATED.
- History: 8x H100 $2.99 → $4.59 (+53.5%), 1x H100 SXM $3.29 → $4.89 (+48.6%), 8x B200 $4.99 → $7.69 (+54.1%), 8x A100 80 GB $1.79 → $3.19 (+78.2%) vs 2025-11-12 snapshot.

## coreweave
- Pricing URL: https://www.coreweave.com/pricing. Evidence: VERIFIED; history VERIFIED-ARCHIVE (2025-12-16 snapshot). Billing increment not stated on page (UNVERIFIED).
- Meters: instance-hour per 8-GPU node, On-Demand and Spot: HGX H100 `$64.56 / hr` (Spot $22.24), H200 $65.12 (Spot $23.68), B200 $115.04 (Spot $40.08), B300 $150.40 (Spot $43.20), GB200 NVL72 (4 GPU) $55.08, GB300 NVL72 contact sales; CPU-only nodes e.g. AMD Turin 192 vCPU $13.74 / Spot $5.21 | object storage Hot `$0.06` / Warm $0.03 / Cold $0.015 per GB / mo, distributed file `$0.070` / GB / mo | egress, intra-CoreWeave transfer, VPC, NAT free | public IP $4.00 / month | Direct Connect 10G $1,250 / mo | reserved "up to 60% discounts over our On-Demand prices" | CKS control plane free, SUNK free*.
- S1: smallest H100 shape is the 8-GPU node, no billing increment published. If per-second/minute pro-rata: 64.56 × 10 / 60 = `$10.76` per node (= $1.345 per GPU, CALCULATED); if one hour is the minimum: $64.56 (UNVERIFIED).
- S3 on-demand: 720 × 64.56 = `$46,483.20` per 8-GPU node (= $5,810.40 per GPU: 46,483.20 / 8). Spot: 720 × 22.24 = `$16,012.80` per node ($2,001.60 per GPU). 1-year: "up to 60%" off = at most 46,483.20 × 0.40 = `$18,593.28` per node-month (CALCULATED lower bound only; actual rate = contact sales).
- S4: 46,483.20 + 100 GB distributed file storage 100 × 0.070 = $7.00 + egress $0 = `$46,490.20` per node ($5,817.40 on a per-GPU basis) CALCULATED.
- History: HGX H100 $49.24 → $64.56 (+31.1%), H200 $50.44 → $65.12 (+29.1%), GB200 NVL72 $42.00 → $55.08 (+31.1%), L40S $18.00 → $26.40 (+46.7%), A100 $21.60 → $33.92 (+57.0%), vs the 2025-12-16 snapshot; storage unchanged.

## Follow-ups
- Fetch Wayback 20260308 / 20260608 / 20260908 snapshots (the CDX endpoint failed; web.archive.org connections were flaky, https worked after http failed) to date each price change for Modal, Lambda, CoreWeave - the 30-80% rises since late 2025 on Lambda and CoreWeave are the headline.
- RunPod: confirm Community vs Secure rate column in the console / page DOM; get active-worker rate; compare GPU rates via a non-JS snapshot (docs or API).
- Lambda: find the filesystem $/GiB-month in the console or a public price list (not on docs).
- CoreWeave: read Spot Terms of Service, "classic pricing", and Forge Pricing; confirm billing granularity in docs.coreweave.com.
- Modal: read /docs/guide/gpu and cold-start docs for scaledown_window, min_containers details; Sandbox GPU rates.
