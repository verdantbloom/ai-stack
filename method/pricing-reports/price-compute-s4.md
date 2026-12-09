# price-compute-s4 report (2026-12-08)

All 17 pages now have a "## Pricing" section before "## Sources". Wayback (archive.org) did not connect from this host (curl exit 7), so every price-history line says "not checked". No price-compute-h1/h2 report existed.

## Per product
| slug | pricing URL | evidence | S1-S4 | meters (vendor name / function / headline rate) | UNVERIFIED |
|---|---|---|---|---|---|
| docker | https://www.docker.com/pricing/ ; https://docs.docker.com/subscription-billing/desktop-license/ | VERIFIED | S1-S3 n/a. S4 = 10 × $15 per user/mo (Team, annual rate) = $150/mo; monthly billing 10 × $16 = $160 (CALCULATED). Alt: 10 × $9 Pro = $90 but Pro is max 1 user | Docker Desktop seat: Pro $9 annual / $11 monthly; Team $15 / $16 (2+ to 100 users); Business $24 annual; Testcontainers Cloud minutes ($3 per 100 extra, $4 per 100 on-demand); Cloud Sandboxes $0.07-$1.12 per hour; Hardened Images Select "Starting at $5k/repo" | Docker Build Cloud minutes not on page; $250 credit terms; Premium Support price; threshold FAQ read on docs page, quote: "fewer than 250 employees AND less than $10 million in annual revenue" (free below both) |
| core-ml | https://developer.apple.com/programs/ | VERIFIED (membership); runtime licence UNVERIFIED | n/a | Developer Program $99 annual; Enterprise $299/year; coremltools BSD-3-Clause | fee waivers; Core ML runtime licence text |
| metal | https://developer.apple.com/programs/ | VERIFIED (membership) | n/a | same $99 / $299 | fee waivers; Metal licence text |
| pytorch | LICENSE on GitHub | VERIFIED | n/a | none; BSD-style | n/a |
| tensorflow, jax, xla, firecracker, gvisor | LICENSE on GitHub | VERIFIED | n/a | none; Apache License 2.0 | n/a |
| executorch | LICENSE on GitHub | VERIFIED | n/a | none; "BSD License" | BSD clause count |
| mlx, onnx-runtime, ggml | LICENSE on GitHub | VERIFIED | n/a | none; MIT | n/a |
| opencl | https://www.khronos.org/adopters | VERIFIED | n/a | Adopter fee 1.2: $10,000 member / $15,000 non-member; 3.0: $25,000 / $30,000; subscription $40,000 / $50,000; renewal $30,000 / $40,000; academic $1,500 | subscription period |
| vulkan | https://www.khronos.org/adopters | VERIFIED | n/a | Subscription $95,000 member / $120,000 non-member; renewal $60,000 / $75,000 | subscription period |
| webgpu | https://www.w3.org/policies/patent-policy/ | VERIFIED (policy) | n/a | none; W3C RF patent policy | that WebGPU's spec is under it was not checked on its own page |
| linux-kernel | https://ubuntu.com/pricing/pro ; https://www.redhat.com/en/store/linux-platforms | VERIFIED | n/a | GPL-2.0 WITH Linux-syscall-note; Ubuntu Pro $25 workstation / $500 server per machine-year; 24/7: $300 / $1,775 infra / $3,400 full; RHEL Server "Starting at US$383.90" | RHEL billing term, RHEL no-cost developer subscription, Ubuntu free trial terms |

## Follow-ups
- Re-run Wayback checks for docker.com/pricing, developer.apple.com/programs, khronos.org/adopters, ubuntu.com/pricing/pro, redhat.com store when the host can reach archive.org.
- Docker: read the Subscription Service Agreement and docs.docker.com/subscription-billing/plans/docker/ for Build Cloud / Offload / Scout limits; read Cloud Sandboxes promo terms.
- Apple: fee-waiver page (nonprofit/education) and Core ML/Xcode licence text.
- RHEL: confirm term and the no-cost Developer subscription page.
- Source lists on the pages: new sources were added at the top of "## Sources" (docker, core-ml appended numbered).
