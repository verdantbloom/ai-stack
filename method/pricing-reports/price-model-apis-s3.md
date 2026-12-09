# Report: price-model-apis-s3 (Sonnet) - 2026-12-08

Slice: groqcloud, cerebras-inference, fireworks-ai, together-ai, mistral-api, mistral-models, deepseek-models, qwen, llama-models.
All 9 pages now carry a `## Pricing` section (before `## Sources`) and new source bullets. Nothing deleted.

## Per product: URL, evidence quality

| page | pricing URL actually used | evidence quality |
|---|---|---|
| groqcloud | https://console.groq.com/docs/models (+ /docs/rate-limits, /batch, /prompt-caching, /flex-processing). https://groq.com/pricing is now a corporate landing page with no rates | VERIFIED token/audio/TTS rates, batch, cache, flex. Developer plan fee, free-tier name/credits, built-in tool fees, reasoning-token billing: UNVERIFIED |
| cerebras-inference | https://www.cerebras.ai/pricing (+ inference-docs rate-limits, prompt-caching, batch .md) | VERIFIED. Only two models on the Developer table. Batch is Private Preview with no discount stated |
| fireworks-ai | https://fireworks.ai/pricing (JS page, text parsed from HTML) | VERIFIED serverless, spot, flex, priority, GPU, training, embeddings. Batch discount, Fast/Ultra-fast rates, US-only premium, free inference credits, reserved GPU price: UNVERIFIED |
| together-ai | https://www.together.ai/pricing (Webflow, parsed) | VERIFIED token tables, GPU-hour, fine-tune, sandbox. Column assignment (input / cached / output) inferred from header order. "Batch API price" table is identical to the serverless table, so no batch discount can be read. PTU rate (JS calculator) UNVERIFIED. One cell odd: Tev1 4B Experimental output "$0.00" |
| mistral-api | https://docs.mistral.ai/inference/pricing (Standard tab, static HTML) + https://mistral.ai/pricing | VERIFIED standard rates, regional +10%. Batch / Priority tab numbers are JS-only (only the 50% / "up to 90%" FAQ text read). Fine-tune, tool-call, rate-limit tiers UNVERIFIED |
| mistral-models | HF API tags + Mistral Large 4 LICENSE (read in full) + docs model-selection | VERIFIED for Apache-2.0 (tags) and Large 4 licence. Medium 3.5 and Devstral 2 are `license:other`, text not read |
| deepseek-models | https://api-docs.deepseek.com/quick_start/pricing + HF LICENSE (MIT, read in full) | VERIFIED, plus one VERIFIED-ARCHIVE snapshot (2025-12-08) |
| qwen | HF API tags + Qwen3.8-2.4T-A95B LICENSE (read in full) | VERIFIED. Qwen3.8-Flash-Next LICENSE not read |
| llama-models | https://www.llama.com/llama4/license/ (read) | VERIFIED 700M MAU, "Built with Llama", "Llama" model-name prefix, AUP link. AUP text and remaining clauses not read |

## Scenario numbers (CALCULATED, USD, list price, no tool-call fees found on any of these)
Formulas: cost = tokens/1M x rate. S1 = 0.06 M in + 0.008 M out. S2 = 0.5 M uncached in + 0.5 M cache-read + 0.1 M out. S3 = 360 M in + 48 M out; second figure 72 M uncached + 288 M cache-read + 48 M out. S4 = (20 M in + 2 M out) + S3 no-cache. Rates are per 1M tokens (input / cache-read / output).

### GroqCloud (gpt-oss cache read = 50% of input, per docs)
- Flagship gpt-oss-120b: `0.33 / 0.165 / 0.71`
  - S1 = 0.06x0.33 + 0.008x0.71 = 0.0198 + 0.00568 = **$0.0255**
  - S2 = 0.5x0.33 + 0.5x0.165 + 0.1x0.71 = 0.165 + 0.0825 + 0.071 = **$0.3185**
  - S3 = 360x0.33 + 48x0.71 = 118.80 + 34.08 = **$152.88**; with 80% cache = 72x0.33 + 288x0.165 + 34.08 = 23.76 + 47.52 + 34.08 = **$105.36**
  - S4 = (20x0.33 + 2x0.71) + 152.88 = 8.02 + 152.88 = **$160.90**
- Cheapest general text model gpt-oss-20b: `0.17 / 0.085 / 0.36`
  - S1 = 0.0102 + 0.00288 = **$0.0131**; S2 = 0.085 + 0.0425 + 0.036 = **$0.1635**
  - S3 = 61.20 + 17.28 = **$78.48**; cached = 12.24 + 24.48 + 17.28 = **$54.00**; S4 = 4.12 + 78.48 = **$82.60**
- Batch = 50% off but does not stack with cache (all batch tokens at 50% of list).

### Cerebras (cached input billed at the full input rate: no discount)
- gpt-oss-120b (cheapest listed): `0.35 / 0.35 / 0.75`
  - S1 = 0.021 + 0.006 = **$0.0270**; S2 = 1.0x0.35 + 0.1x0.75 = **$0.425**
  - S3 = 126.00 + 36.00 = **$162.00**; cached = **$162.00** (same); S4 = (7.00 + 1.50) + 162.00 = **$170.50**
- Qwen 3.8 27B (the only other listed model, dearer): `0.99 / 0.99 / 1.49`
  - S1 = 0.0594 + 0.01192 = **$0.0713**; S2 = 0.99 + 0.149 = **$1.139**
  - S3 = 356.40 + 71.52 = **$427.92**; S4 = (19.80 + 2.98) + 427.92 = **$450.70**

### Fireworks (Standard mode)
- Flagship Kimi K3 (also Ember-1, same price): `3.00 / 0.30 / 15.00`
  - S1 = 0.18 + 0.12 = **$0.300**; S2 = 1.50 + 0.15 + 1.50 = **$3.150**
  - S3 = 1080 + 720 = **$1,800.00**; cached = 216 + 86.40 + 720 = **$1,022.40**; S4 = (60 + 30) + 1800 = **$1,890.00**
- Cheapest listed NVIDIA Nemotron 3.5 Lightning 30B A3B: `0.05 / 0.01 / 0.20`
  - S1 = 0.003 + 0.0016 = **$0.0046**; S2 = 0.025 + 0.005 + 0.02 = **$0.0500**
  - S3 = 18.00 + 9.60 = **$27.60**; cached = 3.60 + 2.88 + 9.60 = **$16.08**; S4 = (1.00 + 0.40) + 27.60 = **$29.00**
- Flex / Spot modes (50% off on listed models) and Priority (+25%) change these; not applied.

### Together AI
- Flagship Kimi K3: same rates as Fireworks, so same results: S1 **$0.300**, S2 **$3.150**, S3 **$1,800.00** / **$1,022.40**, S4 **$1,890.00**.
- Cheapest sensible text model gpt-oss-120B: `0.15 / (no cached rate shown) / 0.60`
  - S1 = 0.009 + 0.0048 = **$0.0138**; S2 (cache-read priced at input rate, since no cached rate is shown) = 1.0x0.15 + 0.06 = **$0.210**
  - S3 = 54.00 + 28.80 = **$82.80**; cached variant n/a (no cached rate); S4 = (3.00 + 1.20) + 82.80 = **$87.00**
  - (Tev1 4B Experimental at `$0.042` input has an unreadable output cell, so not used.)

### Mistral API
- Flagship Mistral Large 4: `0.7 / 0.07 / 2.1`
  - S1 = 0.042 + 0.0168 = **$0.0588**; S2 = 0.35 + 0.035 + 0.21 = **$0.595**
  - S3 = 252.00 + 100.80 = **$352.80**; cached = 50.40 + 20.16 + 100.80 = **$171.36**; S4 = (14.00 + 4.20) + 352.80 = **$371.00**
- Cheapest Ministral 3 (3B): `0.1 / (no cached rate listed) / 0.1`
  - S1 = 0.006 + 0.0008 = **$0.0068**; S2 = 1.0x0.1 + 0.1x0.1 = **$0.110**
  - S3 = 36.00 + 4.80 = **$40.80**; cached n/a; S4 = (2.00 + 0.20) + 40.80 = **$43.00**
- Batch "reduces the price by 50%" (FAQ text), regional endpoints +10%: not applied.

### DeepSeek API (hosted price of the L9 family; PEAK rates; OFF-PEAK = half)
- `deepseek-flash`: `0.3 / 0.006 / 1.2`
  - S1 = 0.018 + 0.0096 = **$0.0276**; S2 = 0.15 + 0.003 + 0.12 = **$0.273**
  - S3 = 108.00 + 57.60 = **$165.60**; cached = 21.60 + 1.728 + 57.60 = **$80.93**; S4 = (6.00 + 2.40) + 165.60 = **$174.00**
  - All-off-peak S3 = 54.00 + 28.80 = **$82.80** (half of peak)
- `deepseek-v4-pro`: `1.32 / 0.044 / 3.96`
  - S1 = 0.0792 + 0.03168 = **$0.1109**; S2 = 0.66 + 0.022 + 0.396 = **$1.078**
  - S3 = 475.20 + 190.08 = **$665.28**; cached = 95.04 + 12.672 + 190.08 = **$297.79**; S4 = (26.40 + 7.92) + 665.28 = **$699.60**

S1-S4 for mistral-models, qwen, llama-models: n/a as artifacts (hosted prices are in their sections). Seat fees: none of the nine has a per-seat API fee; Mistral Vibe Pro `$14.99/mo`, Team `$24.99/user/mo` are chat-app seats, not API, and were not added to S4.

## METERS list (meter as the vendor names it | function it measures | products)
- "input" / "Input" per 1M tokens | prompt tokens processed | all L7 pages
- "output" / "Output" per 1M tokens | generated tokens (reasoning presumably included, not stated by Groq/Cerebras/Mistral) | all L7 pages
- "Cached input" / "(cached)" / "CACHE HIT" per 1M tokens | prompt tokens served from prefix cache | Fireworks, Together, Mistral, DeepSeek; Groq = "50% discount for cached input tokens"; Cerebras = billed at full input rate
- "CACHE MISS" | uncached prompt tokens | DeepSeek
- PEAK / OFF-PEAK (time of day, UTC, weekdays) | when the request runs | DeepSeek
- Priority / Spot / Flex / Fast / Ultra-fast mode | latency and availability class per request | Fireworks; Flex also Groq (same price, 10x limits)
- Batch ("50% lower cost", 24h-7d window) | asynchronous requests | Groq, Mistral (Cerebras: private preview, no rate)
- "per GPU-second" (On Demand), "per GPU-hour" ($8.00 H100 etc.) | dedicated accelerator time | Fireworks; Together "per GPU per hour"
- "Serverless Training API" Prefill / Cached prefill / Sample / Train per 1M tokens | training-loop tokens | Fireworks
- "Supervised Fine-Tuning" / "Direct Preference Optimization" per 1M tokens + "Minimum charge" | dataset tokens x epochs + eval tokens | Together
- PTU (Provisioned Throughput Unit), "Reserve dollars per minute" | reserved token-per-minute capacity | Together; Fireworks Reserved Throughput
- "/1000 Pages" | OCR / document pages | Mistral ($4 OCR 4.1, $2 OCR 3), DeepSeek ($0.225)
- "/Min", "per hour" | audio duration | Mistral Voxtral, Groq Whisper (`$0.111` / `$0.04` per hour), Together (`$0.0015`/audio minute), DeepSeek ASR (`$0.116`/hour)
- "per 1M characters" / "per 10,000 characters" | TTS input text | Groq Orpheus, Mistral Voxtral TTS, Together, DeepSeek
- "per 1,000 successful requests" | search / fetch calls | DeepSeek (`$0.75`)
- per image / per MP / per video | generated media | Together
- "per session (60 minutes)", per vCPU-hour, per GiB RAM-hour, per GiB/month | code-interpreter session, sandbox VM, shared filesystem | Together
- "Regional inference (+10%)" | EU/global endpoint choice | Mistral
- Licence terms (MAU, revenue, MaaS clause, naming) | right to host or sell | llama-models, qwen, mistral-models, deepseek-models

## Key licence findings (the licence is the price)
- DeepSeek V4.x weights: MIT (LICENSE read), no thresholds.
- Llama 4: custom community licence; 700M MAU test at release date; "Built with Llama" display; "Llama" prefix on derived model names; AUP incorporated by reference.
- Qwen: Apache-2.0 on the 27B/35B-A3B/Qwen4-35B-A3B repos (tags). Qwen3.8-2.4T-A95B uses the "Qwen3.8-Max License": show model name above 100M MAU or US$20M monthly revenue; separate licence for MaaS / "AI Work Assistant" businesses above US$50M revenue in 12 months.
- Mistral: Small 4, Ministral 3, Devstral Small 2 Apache-2.0 (tags + docs). Large 4: "Mistral Ecosystem Open-Weight License" (modified MIT): separate commercial licence required if you operate a "Model as a Service" business; internal use free. Mistral's own FAQ ("Apache 2.0 licensed for research/individual use ...") contradicts the repo tags; flagged on the page.

## UNVERIFIED items
- Groq: Developer plan monthly fee, free-plan credits, built-in tool (search/code) fees, whether gpt-oss reasoning tokens bill as output; models page says Developer 250K TPM while rate-limits page shows 8K TPM "base" limits (discrepancy kept, console limits page is behind login).
- Cerebras: whether ZDR is plan-gated; minimum credit purchase; dedicated endpoint price.
- Fireworks: batch discount, Fast / Ultra-fast rates, US-only premium, reserved-GPU rates, free inference credits.
- Together: Provisioned Throughput rates, batch discount, free credits, rate-limit tiers, serverless Llama 4 rates.
- Mistral: batch / priority per-model rates, fine-tuning, tool-call fees, API rate-limit tiers, Medium 3.5 and Devstral 2 licence text.
- Qwen: Flash-Next licence text; Alibaba's own hosted API price. Llama: AUP text, other licence clauses, Llama 3.x licence text.

## Price history (Wayback)
- DeepSeek: done. 2025-12-08 snapshot (deepseek-chat / V3.2, `$0.028 / $0.28 / $0.42`) vs today (Flash `$0.006 / $0.3 / $1.2` peak). About 140 distinct digests in the CDX list, so many intermediate edits; dates of individual rate changes not pinned down. Written on the page.
- Groq: CDX request failed (curl exit 7); available API gave a 2025-12-06 snapshot of groq.com/pricing (not opened). Not compared. Groq pricing URL has moved to docs, so history of console.groq.com/docs/models was also not obtained (available API timed out for 20260308).
- Fireworks: CDX list shows at least 12 digests between 2025-12-01 and 2026-02-23 (page changes often); not compared.
- Cerebras, Together, Mistral, Qwen, Llama: not checked (budget). Pages say "not checked (see report)".
- Wayback tip: `http://web.archive.org/...` returned curl exit 7 here; `https://web.archive.org/web/<ts>id_/<url>` works.

## Follow-ups
1. Run the Wayback comparison for groq console docs, cerebras, together, mistral docs pricing, fireworks (oldest vs newest snapshot) and fill the "Price history" lines.
2. Open Mistral's Batch and Priority tabs in a browser (JS-rendered) and record the per-model rates; also fine-tuning and tool-call prices.
3. Together: confirm the column order and the batch discount via https://docs.together.ai (batch inference page); read PTU rates.
4. Fireworks: read docs.fireworks.ai batch-inference page for the discount; read Fast / Ultra-fast mode rates.
5. Groq: read built-in tools page (browser search / code execution fees) and the plans page for the Developer tier fee.
6. Read the Llama 4 AUP and the full licence for other clauses; read Qwen3.8-Flash-Next LICENSE and Mistral-Medium-3.5 / Devstral-2 LICENSE files.
7. Rate-limit tiers (what spend unlocks them) for Mistral, Together, Fireworks, DeepSeek (`/quick_start/rate_limit/`).
8. Cheap cross-check: Groq `llama-3.1-8b-instant` moved to "Enterprise / ContactSales" - older secondary sources list `$0.05 / $0.08`; lead may want to flag this in the compare page.
