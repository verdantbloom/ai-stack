# Researcher brief: price-compute-s4 (Sonnet) - ML frameworks, graphics/compute APIs, containers and OS

Your agent name: price-compute-s4. Report: pricing/reports/price-compute-s4.md.
Your pages (17, mostly short): docker, core-ml, metal, pytorch, tensorflow, jax, xla, executorch, mlx,
onnx-runtime, ggml, opencl, vulkan, webgpu, firecracker, gvisor, linux-kernel.
Do the paid one first: docker; then core-ml and metal (Apple Developer Program); then the rest.

Focus:
- docker: Docker Engine / Moby is Apache-2.0 (free). Docker Desktop: subscription plans Personal / Pro / Team /
  Business per user per month (monthly vs annual billing), and the COMPANY-SIZE THRESHOLD above which Docker
  Desktop needs a paid plan - quote the Docker Subscription Service Agreement / FAQ words exactly ("more than 250
  employees OR more than $10 million in annual revenue"? - verify). Also Docker Hub pull rate limits per plan,
  Docker Build Cloud minutes, Docker Scout, Testcontainers Cloud / Docker Offload if listed, and what each plan
  gates (SSO, SCIM, image access management, audit logs). Scenario S4 = 10 seats on the cheapest plan a company
  above the threshold may use, for one month (formula); S1-S3 n/a.
- core-ml, metal: frameworks are free with Xcode on Apple platforms (proprietary, Apple-only - lock-in under "Limits
  that act like prices"); distribution through the App Store needs the Apple Developer Program, USD 99 per
  membership year (verify; Enterprise programme price too); fee waivers for nonprofits/education if stated.
  coremltools is BSD-3-Clause (verify).
- pytorch (BSD-3-style), tensorflow (Apache-2.0), jax (Apache-2.0), xla/OpenXLA (Apache-2.0), executorch (BSD),
  mlx (MIT), onnx-runtime (MIT), ggml (MIT), opencl (Khronos spec; free; conformance/adopter fee for using the
  trademark - find Khronos adopters fee if public), vulkan (same, Khronos adopter programme), webgpu (W3C spec,
  royalty-free W3C patent policy), firecracker (Apache-2.0; you pay the host), gvisor (Apache-2.0; you pay the host),
  linux-kernel (GPL-2.0 with syscall note; paid support from Red Hat / Canonical: RHEL subscription and Ubuntu Pro
  prices per machine-year - give the public list price if shown, e.g. Ubuntu Pro free for personal use up to 5
  machines; RHEL for developers no-cost). Mention any hosted/managed offering only if it is the same vendor's
  (e.g. TensorFlow/JAX on Google Cloud TPU is a different page: just link [[ai-stack/products/google-compute-engine|Google Compute Engine]]).
- Keep free-software sections short: a single meter row with the licence quote, "none" lines where nothing applies,
  but always all six bold lines.

Known URLs: https://www.docker.com/pricing/ , https://www.docker.com/legal/docker-subscription-service-agreement/ ,
https://docs.docker.com/subscription/details/ , https://docs.docker.com/docker-hub/usage/ ,
https://developer.apple.com/programs/ , https://developer.apple.com/support/compare-memberships/ ,
https://ubuntu.com/pricing/pro , https://www.redhat.com/en/store/linux-platforms ,
https://www.khronos.org/adopters , repo LICENSE files on GitHub.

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
