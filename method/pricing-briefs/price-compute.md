# Area-lead brief: price-compute (Opus) - pricing pass, L10-L14: ML frameworks, kernels, GPU runtimes, OS/containers, compute infrastructure

You are the area lead "price-compute". The shared rules are prepended above; read context/taxonomy.md and
context/page-format.md first. Your area is exactly these 39 product pages in wiki/ai-stack/products/ (touch no
other product page; five other area leads are editing the rest at the same time):

L10 (10): core-ml, executorch, jax, mlx, onnx-runtime, openvino, pytorch, tensorflow, tensorrt, xla
L11 (8): cublas, cudnn, cutlass, flashattention, ggml, nccl, onednn, triton-lang
L12 (7): cuda, metal, opencl, rocm, sycl-oneapi, vulkan, webgpu
L13 (7): docker, firecracker, gvisor, kubernetes, linux-kernel, nvidia-container-toolkit, nvidia-gpu-driver
L14 (7): aws-ec2, azure-vms, coreweave, google-compute-engine, lambda-cloud, modal, runpod

## What must exist when you stop
1. Every page listed above has a "## Pricing" section in the exact format of the shared rules (inserted before
   "## Sources"; its sources appended to "## Sources"; nothing else on the page deleted). A product with truly
   nothing to price still gets the section with a one-line reason (e.g. "open specification, free, CC-BY-4.0").
2. wiki/ai-stack/compare/pricing-l10-l14.md, written by YOU (not a researcher), with frontmatter `title:` and:
   (a) a METERS table: one row per product - meter name as the vendor calls it | the function it measures |
   headline rate | link to the product page; (b) the SCENARIO table S1-S4 (one row per product the layer allows,
   every cell CALCULATED with the formula and rates shown in a "Workings" section below the table, or "n/a");
   (c) "What the pricing pages don't tell you": the fine print you found (idle billing, minimums, rounding,
   overage, tier gates, expiring credits, rate limits that force an upgrade), each with a quoted source;
   (d) links: [[ai-stack/pricing|Pricing hub]] and [[ai-stack/meters-glossary|Meters glossary]] (the lead writes
   those two pages - do not create them).
3. pricing/reports/price-compute.md: coverage table (product | has Pricing section | evidence quality | pricing URL),
   a METERS LIST for the glossary (meter | vendor's name for it | products), the errors you fixed in review,
   UNVERIFIED items, your agents and their cost, Follow-ups.

## Area focus
- L10-L13 are mostly free software. For each: licence (and whether it is open source, or free-of-charge proprietary such as CUDA/cuDNN/TensorRT under an EULA - quote the redistribution/hardware restriction), then any paid tier: NVIDIA AI Enterprise per-GPU subscription, Docker Desktop/Business seats and the company-size threshold above which Docker Desktop needs a paid plan, managed Kubernetes control-plane fee per cluster-hour (EKS/GKE/AKS), Red Hat/Canonical/Intel support, Apple developer programme for Core ML/Metal distribution, Firecracker/gVisor (free; you pay the host). Keep these sections short but exact. Platform lock-in that acts like a price belongs under "Limits that act like prices".
- L14 is the heavy part (aws-ec2, azure-vms, google-compute-engine, coreweave, lambda-cloud, modal, runpod) - give it your best researchers and at most 4 of these pages per researcher: GPU instance per-hour prices for the current GPU types (H100, H200, B200/Blackwell, L4/A10/T4 class, A100 where still listed) on-demand, spot/preemptible, 1-year and 3-year reserved/committed/savings-plan, capacity blocks or reservations; billing granularity (per second with a 60 s minimum? per hour?), minimum commitments, what is billed when stopped (disks, IPs), egress per GB, storage per GB-month, serverless GPU per-second rates and cold-start/idle (scale-to-zero, keep-warm, container idle timeout), free monthly credits (Modal), community vs secure cloud (RunPod), CPU and memory billed separately from the GPU (Modal), sandbox prices (Modal). Region: us-east (N. Virginia / East US / us-east1 or us-central1 - say which).
- Scenarios (model tokens do not apply; convert to machine time): S1 = 10 minutes of one H100-class GPU (serverless per-second where offered, else the minimum billable period of an on-demand instance). S2 = n/a. S3 = one H100-class GPU on-demand for 720 hours, plus the same on spot and on a 1-year commitment. S4 = S3 + 100 GB storage + 100 GB egress. Name the exact instance type used (if the smallest H100 shape has 8 GPUs, say so and give the per-GPU figure CALCULATED). L10-L13: n/a (free) except paid tiers such as NVIDIA AI Enterprise per GPU-year or a managed Kubernetes control plane for 720 hours.

## How to run the area (you manage a small team; do not do all the page work yourself)
- Split the product list into slices of about 8-12 products (group by vendor/kind so one researcher reads related
  pricing pages; put fewer products in a slice of heavy pages, more in a slice of free/open-source pages). Write
  one brief per slice to pricing/briefs/price-compute-s<N>.md (writing briefs there is allowed) and start one Sonnet
  researcher per slice, one Bash call each:
  `<workdir>/pricing/spawn.sh sonnet price-compute-s1 briefs/price-compute-s1.md 3.5`
  YOUR QUOTA: at most 4 Sonnet researchers (cap 3.5 each) and at most 2 Haiku clerks (cap 0.8 each):
  `<workdir>/pricing/spawn.sh haiku price-compute-h1 briefs/price-compute-h1.md 0.8`
  The spawn limits are shared by all six areas, so never exceed your quota, and never reuse a name (a used name
  is refused). Names must start with "price-compute-". Never use the Task tool or background agents.
- Each researcher brief must be self-contained (the shared rules are prepended automatically): the exact list of
  page slugs, the area focus above (copy the relevant bullets), the pricing URLs you already know, the scenario
  definitions adapted to this area, and the deliverables: the "## Pricing" section written into each page with
  the Edit tool, plus pricing/reports/<agent-name>.md listing per product: pricing URL, the scenario numbers
  S1-S4 with formulas, a meters list, and anything UNVERIFIED. Tell them: edit only the listed pages; write each
  page as soon as it is researched (do not batch to the end - the budget can run out); quote word for word; if a
  pricing page will not load with WebFetch, try `curl -sL -A "Mozilla/5.0" <url>`, then the docs page, then the
  newest Wayback snapshot (label it VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED.
- Haiku clerks do mechanical work only: for a list of pricing URLs you give them, run the Wayback
  available/CDX curl commands from the shared rules (timestamps 20251208, 20260308, 20260608, 20260908), fetch
  the snapshots where the digest changed, and report date | old value -> new value | snapshot URL in
  pricing/reports/<clerk-name>.md; and check that URLs resolve. Start them as soon as you know the pricing URLs
  (they need the URL list in their brief; 10-15 URLs per clerk is realistic). You or the researchers then put
  the result in the "Price history" line of each section; where nothing was found write "no change found
  (Wayback checked <dates>)" or "not checked" - never invent history.
- Wait with `<workdir>/pricing/wait.sh price-compute-s1 price-compute-s2 ...` (one Bash call, set the
  Bash timeout to 600000; it waits up to 9 minutes per call and prints DONE or still running - repeat until all
  are DONE). While waiting, research the hardest 2-3 products' fine print yourself and draft the compare page.
- Review: when researchers finish, read every Pricing section in your area. Check with python3 that each page
  has "## Pricing", the six bold lines (Modifiers, Free tier and credits, Tier gates, Limits that act like
  prices, Idle / hidden costs, Price history), a "Checked 2026-12-08" line, and that "## Sources" still exists
  and the page did not shrink (the pre-pass copy of the wiki is in pricing/wiki-before-pricing.tgz; do not
  unpack it into the wiki). Re-fetch and check at least 2 rates per researcher against the live page; recompute
  every scenario number you put in the compare page. Fix errors directly in the pages and list them in your
  report. If a researcher died early (budget), finish its remaining pages yourself, shortest acceptable form first.
- Budget discipline: your own cap is USD 8. Get the researchers started within your first few turns (before deep
  reading), write the compare page skeleton early and extend it, and keep about USD 1.5 for review and the report.

## Conventions
- Wikilinks: [[ai-stack/products/<slug>|Name]]. Rates as `$3.00 / 1M input tokens`, always with the unit.
- Evidence labels exactly: VERIFIED, VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED. Every table row has one.
- Do not copy a rate from memory: a rate you did not read today on a page is UNVERIFIED, even if you are sure.
  Model names and prices change often; trust the live page over what you remember.
- Where the same vendor meter is documented on a page of another area (e.g. token rates on the L7 API page),
  link that page instead of repeating the table; only repeat the one or two rates a scenario needs.
- Scenario constants (everyone uses the same): S1 = 10 min, 20 tool calls, 60k in + 8k out. S2 = 1M in (50% cache
  hits = 500k uncached + 500k cache-read) + 100k out. S3 = 30 days x 200 sessions/day = 6,000 sessions =
  1,000 session-hours, 120,000 tool calls, 360M in + 48M out; "running 24/7" = 720 wall-clock hours where a
  product bills uptime. S4 = 10 seats + 10 x (2M in + 200k out) = 20M in + 2M out, + one S3.
- Your final reply is the text of pricing/reports/price-compute.md.
