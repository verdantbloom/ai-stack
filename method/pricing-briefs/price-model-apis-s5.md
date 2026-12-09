# Researcher brief: price-model-apis-s5 (Sonnet) - Inference servers (L8) and model formats (L9) - mostly open source, light pages

Your agent name: price-model-apis-s5. Report: pricing/reports/price-model-apis-s5.md

## Your pages (wiki/ai-stack/products/<slug>.md), in this order
- nvidia-nim (L8)
- ollama (L8)
- ray-serve (L8)
- nvidia-dynamo (L8)
- tensorrt-llm (L8)
- triton-inference-server (L8)
- vllm (L8)
- sglang (L8)
- kserve (L8)
- llama-cpp (L8)
- localai (L8)
- mlx-lm (L8)
- gguf (L9)
- safetensors (L9)
- onnx (L9)
- lora-adapters (L9)
- quantization-formats (L9)

## Pricing URLs to start from (verify; find better ones if these moved)
- https://www.nvidia.com/en-us/data-center/products/ai-enterprise/
- https://build.nvidia.com/
- https://ollama.com/pricing
- https://www.anyscale.com/pricing
- https://github.com/<org>/<repo> LICENSE files

## Slice-specific focus
Do the paid ones first (NIM / AI Enterprise per-GPU per-year and per-GPU-hour cloud marketplace price, NIM free for development via NVIDIA Developer Program; Ollama Free/Pro/Max plans and their usage limits; Anyscale per-hour pricing for Ray Serve). Then the open-source servers: licence from the repo LICENSE file (VERIFIED by reading it), paid managed routes if any (e.g. KServe in managed platforms, Dynamo via AI Enterprise), and a line that the real cost is the GPU. Formats: free format + licence + one line on the cost effect (VRAM per parameter at fp16 vs 8-bit vs 4-bit - cite a source). Keep these sections short; the shortest acceptable form is fine for pure formats. S1-S4: n/a for all except where a hosted per-token/per-hour price exists (Ollama cloud plans: give the monthly plan price for S4 if usable).

## Who you are
You are a Sonnet researcher in area "price-model-apis" (layers L7 model APIs & gateways, L8 inference servers,
L9 model artifacts). Your lead (price-model-apis) reviews your work and writes the compare page; you do NOT write
compare pages, layer pages or vendor pages. Do not start any agents.

## Deliverables
1. A "## Pricing" section (exact format from the shared rules above) in EACH page of your slice, written with the
   Edit tool, inserted immediately before "## Sources"; append the pricing URLs you used (with "accessed
   2026-12-08") as new bullets at the end of "## Sources". Delete nothing. Required lines, spelled exactly:
   `Checked 2026-12-08 · pricing page: <url>`, then the table, then the six bold lines `**Modifiers:**`,
   `**Free tier and credits:**`, `**Tier gates:**`, `**Limits that act like prices:**`, `**Idle / hidden costs:**`,
   `**Price history (last 12 months):**`. If a line has nothing, write "none found" / "n/a" with a reason.
2. WRITE EACH PAGE AS SOON AS IT IS RESEARCHED. Do not batch to the end - your budget can run out. Do the pages
   in the order listed (most important first).
3. pricing/reports/<your-agent-name>.md: per product - pricing URL, evidence quality, scenario numbers S1-S4 with
   formulas (L7 APIs only; else n/a), a METERS list (meter as the vendor names it | function it measures |
   products), UNVERIFIED items, Follow-ups. Start this file after your first page and extend it as you go.

## Evidence rules (strict)
- Quote rates WORD FOR WORD from the live page, with URL + "accessed 2026-12-08". Never copy a rate from memory -
  model names and prices change often; a rate you did not read today is UNVERIFIED even if you are sure.
- If WebFetch fails or returns a JS shell, try `curl -sL -A "Mozilla/5.0" <url>` (one plain command, no pipes;
  output may be large - prefer docs pages/markdown versions), then the vendor's docs page, then the newest
  Wayback snapshot (label VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED.
- Labels exactly: VERIFIED, VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED. Every table row has one.
- Rates written as `$3.00 / 1M input tokens` - always with the unit. USD; state region if prices vary.
- "Contact sales" stays "contact sales".
- Price history: for each pricing URL run the Wayback commands from the shared rules (available API at
  20251208, 20260308, 20260608, 20260908 and the CDX list). If you have the time, fetch the oldest snapshot and
  compare the headline rates; write `date | change | snapshot URL`, or "no change found (Wayback checked
  <dates>)", or "not checked". Never invent history. Do this AFTER all pages have their section.

## What to record (area focus)
- L7 model APIs: a per-model token table (current flagship, mid, small models - input / output / cached-input
  read / cache write (5-minute and 1-hour where they differ) per 1M tokens), then every modifier with its exact
  rate: batch discount, long-context surcharge (threshold and both rates), priority / flex / scale /
  provisioned-throughput tiers, data-residency or regional uplift, fast modes, reasoning/thinking tokens billed
  as output, tool-use system-prompt token overhead, built-in tool fees (web search per 1k, code execution per
  container-hour, file search per GB-day and per 1k calls, computer use), image/audio/video token or per-unit
  rates, embeddings, fine-tuning (training + hosted inference), grounding fees. Rate-limit tiers and what
  spend unlocks them. Put the token table as rows of the main table (meter = "input tokens - <model>", etc.)
  or as a compact second table directly under it - either is fine, but every row carries evidence + source.
- Gateways (OpenRouter, LiteLLM, Portkey, Cloudflare AI Gateway, HF Inference Providers, Vertex, Bedrock, Azure
  Foundry Models): markup or platform fee on top of the provider price (credit-purchase fee, BYOK fee,
  per-log/per-request fees, seat plans), whether cache/batch discounts pass through, cross-region inference
  pricing, provisioned throughput units and their commitment terms.
- openai-assistants-api / openai-responses-api: tokens are at the OpenAI API rate (link
  [[ai-stack/products/openai-api|OpenAI API]]) - document the tool and storage meters specific to them, and
  any deprecation date that forces a migration.
- L8 inference servers: free open source (state the licence, from the repo LICENSE); then the paid route:
  NVIDIA NIM / AI Enterprise per-GPU licence, Ollama cloud plans, Hugging Face Inference Endpoints for TGI,
  Anyscale for Ray Serve, managed KServe offerings, etc. Real cost = the GPU underneath - link
  [[ai-stack/layers/l14-compute|L14]] or the relevant L14 product page if one exists (check with Glob
  wiki/ai-stack/products/*.md, do not invent links).
- L9 model artifacts: the LICENCE is the price. Record the licence name, commercial-use terms, revenue/MAU
  thresholds, attribution or naming requirements, acceptable-use limits; for proprietary families
  (claude-models, gpt-models, gemini-models) a compact current per-model token table with a link to the L7
  page (do not repeat the full modifier list - link it). Hugging Face Hub: Pro/Team/Enterprise seats, storage
  per TB, Inference Endpoints and Spaces hardware per hour. Formats (gguf, safetensors, onnx, lora-adapters,
  quantization-formats): free format (licence), one line on what it changes in cost (e.g. quantised weights
  need less VRAM).
- Where a rate is documented on another page of the wiki (e.g. token rates on the L7 API page), link that page
  instead of repeating the table; repeat only the one or two rates a scenario needs.

## Scenarios (L7 APIs and gateways only; for L8/L9 write n/a unless a hosted per-token/per-hour price exists)
Price each L7 API on its current FLAGSHIP model AND its CHEAPEST current text model. Show formula + rates; label
CALCULATED. Put them in your report (not in the page; the lead's compare page uses them).
- S1 = 60k input + 8k output tokens (+ 20 tool calls: add any per-call tool fee if the product charges one).
- S2 = 500k uncached input + 500k cache-read input + 100k output (ignore the cache write but give its rate).
- S3 = 360M input + 48M output per month (no caching); second figure with 80% of input as cache reads
  (288M cache-read + 72M uncached).
- S4 = 20M input + 2M output for the team, plus one S3 (no-cache figure). Add seat fees if the product has them.
- Gateways: provider price (use the underlying provider's list rate for one named model) + gateway fee.

## Conventions
- Wikilinks: [[ai-stack/products/<slug>|Name]]. Edit only the pages in your slice.
- If a pricing page is huge, use WebFetch with a precise question ("list every price row for X, verbatim").
