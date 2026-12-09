# price-model-apis-s5 report (L8 inference servers, L9 formats) - 2026-12-08

All 17 pages in the slice now have a "## Pricing" section before "## Sources". The sources section on each page was extended. Nothing was deleted.

## Per product
| product | pricing URL | evidence quality |
|---|---|---|
| nvidia-nim | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html ; https://docs.nvidia.com/nim/large-language-models/about-nim-llm/nim-offerings.md | VERIFIED (list prices, free tiers, 90-day trial). Developer Program / build.nvidia.com hosted credits UNVERIFIED (JS shell). |
| ollama | https://ollama.com/pricing | VERIFIED (plans, credits, token table, concurrency). MIT from LICENSE file. History compared against 2026-01-21 snapshot only. |
| ray-serve | https://www.anyscale.com/pricing | VERIFIED rates in Anyscale Credits (AC); AC-to-USD conversion NOT stated on the page text -> UNVERIFIED. Apache-2.0 from LICENSE. |
| nvidia-dynamo | none; licence file | Apache 2.0 VERIFIED. "Dynamo Enterprise" price UNVERIFIED (no source). |
| tensorrt-llm | none; licence file | Mixed licence VERIFIED (Apache 2.0 + NVIDIA Software License Agreement for listed kernel dirs). Support price applicability UNVERIFIED. |
| triton-inference-server | none; licence file | BSD-style text VERIFIED (licence name not printed in the head I read; I called it "BSD 3-clause form"). |
| vllm, sglang, kserve | licence files | Apache 2.0 VERIFIED. Managed KServe vendors not looked up (UNVERIFIED). |
| llama-cpp, localai, mlx-lm | licence files | MIT VERIFIED. |
| gguf | ggml LICENSE | MIT VERIFIED (spec lives in ggml repo). |
| safetensors, onnx | repo LICENSE | Apache 2.0 VERIFIED. |
| lora-adapters | peft LICENSE | PEFT Apache 2.0 VERIFIED; adapter-inherits-base-licence not legally verified. |
| quantization-formats | none | Tool licences UNVERIFIED except GPTQModel (stated in page). Memory figures VERIFIED from Transformers docs. |

## Scenarios S1-S4
- S1, S2, S3: n/a for every product in the slice (self-hosted or per-GPU/per-hour; no per-token API). Exception: Ollama cloud, below.
- Ollama cloud, gpt-oss:120b (page rates: $0.15 / 1M input, $0.60 / 1M output; cached $0.014 / 1M):
  - S1 = 60k in + 8k out: 0.06 x 0.15 + 0.008 x 0.60 = 0.009 + 0.0048 = $0.0138 (CALCULATED). 20 tool calls: no per-call fee found.
  - S2 = 500k uncached + 500k cached + 100k out: 0.5 x 0.15 + 0.5 x 0.014 + 0.1 x 0.60 = 0.075 + 0.007 + 0.06 = $0.142 (CALCULATED).
  - S3 = 360M in + 48M out: 360 x 0.15 + 48 x 0.60 = 54 + 28.8 = $82.80; with 80% cached: 72 x 0.15 + 288 x 0.014 + 28.8 = 10.8 + 4.032 + 28.8 = $43.632 (CALCULATED).
  - S4 = 20M in + 2M out + S3 (no cache): 20 x 0.15 + 2 x 0.60 = 3 + 1.2 = $4.20; + $82.80 = $87.00 token cost (CALCULATED). Per the plan: Team is "$500 / mo." with "$1,000 of usage credits" so $87 would fit inside the credits, but the plan fee is the floor: $500/mo (VERIFIED price). Alternative: 10 x Pro at "$20 / mo" = $200/mo with $600 credits in total (CALCULATED); but "Ollama is one account per person" and the shared agent would need an account. Pay-as-you-go: $87.00 with no fee ("No service fees").
  - Same on cheapest listed model gpt-oss:20b ($0.07 in, $0.30 out, $0.035 cached): S1 = 0.06 x 0.07 + 0.008 x 0.30 = $0.0066; S3 = 360 x 0.07 + 48 x 0.30 = 25.2 + 14.4 = $39.60 (CALCULATED). Cheaper per-token models exist in the table (e.g. nemotron-3-super $0.015 in / $0.60 out) but I did not price them.
  - S3 concurrency: 200 sessions/day, with "3 concurrent requests" on PAYG/Pro - fine for sequential agent; not checked against real load.
- NVIDIA AI Enterprise (for NIM / Dynamo / TRT-LLM / Triton at S3 "always-on" size, per GPU): 1 GPU for 30 days on cloud marketplace = 24 x 30 x $1 = $720 licence on top of instance (CALCULATED); self-managed $4,500 / 12 = $375 per GPU-month (CALCULATED). GPU rental not priced here (L14).

## METERS list
| meter as vendor names it | function it measures | products |
|---|---|---|
| "$ / GPU" per 1/2/3/4/5-year subscription (list pricing) | licence to run AI Enterprise software per installed GPU | nvidia-nim (and plausibly dynamo, tensorrt-llm, triton - UNVERIFIED applicability) |
| "$1 / hour / GPU + CSP Instance Cost(s)" | licence per GPU-hour on AWS/Azure/GCP marketplaces | nvidia-nim |
| "usage credits" ($ per month included) | pooled dollar allowance consumed by cloud tokens | ollama (Pro $60, Max $300, Team $1,000 shared) |
| "Input / Cached input / Output" per million tokens (with Off-Peak rate) | cloud tokens at model rate | ollama |
| "concurrent requests" | parallel cloud requests (limit acting like a price) | ollama (3/3/10) |
| "AC /hr" per instance type, billed per minute | cluster compute time | ray-serve (Anyscale) |
| GPU-hour (provider's) | the real cost of every self-hosted server | all L8 pages |
| bytes per parameter (2 bf16, ~1 at 8 bit, ~0.5-0.6 at 4 bit) | weight memory -> number/size of GPUs | all L9 format pages |

## UNVERIFIED items
- NVIDIA Developer Program free-credit/hosted catalogue rate limits (build.nvidia.com FAQ is a JS shell).
- AC -> USD conversion on Anyscale; BYOC compute rates; Anyscale KubeRay trial terms.
- Whether "Dynamo Enterprise" / TensorRT-LLM / Triton support is covered by the AI Enterprise per-GPU price.
- Managed KServe vendor prices; any hosted LocalAI.
- Licence names of quantisation tools other than GPTQModel.

## Notes on history
- NVIDIA pricing doc: CDX has 11 digests 2025-12-05..2026-12-07; the 2026-12-07 digest equals the 2026-01-14 digest. I did not diff the snapshots; the page says "not checked" at rate level.
- Ollama: structural change since 2026-01-21 (Free/Pro/Max flat plans with unquantified limits -> PAYG + Pro $20 + Max $100 + Team $500, with dollar credits). About 100 CDX digests; not individually diffed. The 2026-09-09 snapshot fetch failed (connection error).
- Anyscale: 8 CDX digests; not diffed ("not checked").
- Wayback "available" API was not used; CDX only.

## Follow-ups
- Read the AI Enterprise licensing page text (licensing.html) for what is covered per software component (NIM, Dynamo, Triton).
- Price the managed routes for KServe (e.g. cloud / OpenShift AI) and Hugging Face Inference Endpoints for TGI-style serving.
- Diff Ollama snapshots in March / June / September 2026 to date the plan change.
- Page-wide: the nvidia-nim frontmatter says "free developer access terms UNVERIFIED" - now partly resolved (nim-offerings.md says no charge under applicable licence terms; actual licence text not read).
