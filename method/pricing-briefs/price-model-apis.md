# Area-lead brief: price-model-apis (Opus) - pricing pass, L7-L9: model APIs and gateways, inference servers, model artifacts

You are the area lead "price-model-apis". The shared rules are prepended above; read context/taxonomy.md and
context/page-format.md first. Your area is exactly these 45 product pages in wiki/ai-stack/products/ (touch no
other product page; five other area leads are editing the rest at the same time):

L7 (18): amazon-bedrock, anthropic-api, azure-ai-foundry-models, cerebras-inference, cloudflare-ai-gateway,
  fireworks-ai, gemini-api, groqcloud, hf-inference-providers, litellm, mistral-api, openai-api, openai-
  assistants-api, openai-responses-api, openrouter, portkey, together-ai, vertex-ai
L8 (13): kserve, llama-cpp, localai, mlx-lm, nvidia-dynamo, nvidia-nim, ollama, ray-serve, sglang, tensorrt-
  llm, tgi, triton-inference-server, vllm
L9 (14): claude-models, deepseek-models, gemini-models, gemma, gguf, gpt-models, hugging-face-hub, llama-
  models, lora-adapters, mistral-models, onnx, quantization-formats, qwen, safetensors

## What must exist when you stop
1. Every page listed above has a "## Pricing" section in the exact format of the shared rules (inserted before
   "## Sources"; its sources appended to "## Sources"; nothing else on the page deleted). A product with truly
   nothing to price still gets the section with a one-line reason (e.g. "open specification, free, CC-BY-4.0").
2. wiki/ai-stack/compare/pricing-l7-l9.md, written by YOU (not a researcher), with frontmatter `title:` and:
   (a) a METERS table: one row per product - meter name as the vendor calls it | the function it measures |
   headline rate | link to the product page; (b) the SCENARIO table S1-S4 (one row per product the layer allows,
   every cell CALCULATED with the formula and rates shown in a "Workings" section below the table, or "n/a");
   (c) "What the pricing pages don't tell you": the fine print you found (idle billing, minimums, rounding,
   overage, tier gates, expiring credits, rate limits that force an upgrade), each with a quoted source;
   (d) links: [[ai-stack/pricing|Pricing hub]] and [[ai-stack/meters-glossary|Meters glossary]] (the lead writes
   those two pages - do not create them).
3. pricing/reports/price-model-apis.md: coverage table (product | has Pricing section | evidence quality | pricing URL),
   a METERS LIST for the glossary (meter | vendor's name for it | products), the errors you fixed in review,
   UNVERIFIED items, your agents and their cost, Follow-ups.

## Area focus
- L7 model APIs: a per-model token table (current flagship, mid, small models - input / output / cached-input read / cache write (5-minute and 1-hour where they differ) per 1M tokens), then every modifier with its exact rate: batch discount, long-context surcharge (threshold and both rates), priority / flex / scale / provisioned-throughput tiers, data-residency or regional uplift, fast modes, reasoning/thinking tokens billed as output, tool-use system-prompt token overhead, built-in tool fees (web search per 1k, code execution per container-hour, file search per GB-day and per 1k calls, computer use), image/audio/video token or per-unit rates, embeddings, fine-tuning (training + hosted inference), grounding fees. Rate-limit tiers and what spend unlocks them.
- Gateways (OpenRouter, LiteLLM, Portkey, Cloudflare AI Gateway, HF Inference Providers, Vertex, Bedrock, Azure Foundry Models): markup or platform fee on top of the provider price (credit-purchase fee, BYOK fee, per-log/per-request fees, seat plans), whether cache/batch discounts pass through, cross-region inference pricing, provisioned throughput units and their commitment terms.
- openai-assistants-api / openai-responses-api: tokens are at the OpenAI API rate (link openai-api) - document the tool and storage meters specific to them, and any deprecation date that forces a migration.
- L8 inference servers: free open source (licence) for most; then the paid route: NVIDIA NIM / AI Enterprise per-GPU licence, Ollama cloud plans, Hugging Face Inference Endpoints for TGI, Anyscale for Ray Serve, etc. Real cost = the GPU underneath (link the L14 pages).
- L9 model artifacts: the LICENCE is the price. Record the licence name, commercial-use terms, revenue/MAU thresholds, attribution or naming requirements, acceptable-use limits; for proprietary families (claude-models, gpt-models, gemini-models) a compact current per-model token table with a link to the L7 page; Hugging Face Hub: Pro/Team/Enterprise seats, storage per TB, Inference Endpoints and Spaces hardware per hour. Formats (gguf, safetensors, onnx, lora-adapters, quantization-formats): free format (licence), one line on what it changes in cost (e.g. quantised weights need less VRAM).
- Scenarios: price S1-S4 for each L7 API on its flagship AND its cheapest current model. S2 = 500k uncached input + 500k cache-read input + 100k output (default: ignore the cache write, note it and give the write rate). S3 = 360M in + 48M out per month (no caching; add a second figure with 80% of input as cache reads). S4 = 20M in + 2M out for the team + S3. Gateways: provider price + gateway fee. L8/L9: n/a except where a hosted per-token or per-hour price exists.

## How to run the area (you manage a small team; do not do all the page work yourself)
- Split the product list into slices of about 8-12 products (group by vendor/kind so one researcher reads related
  pricing pages; put fewer products in a slice of heavy pages, more in a slice of free/open-source pages). Write
  one brief per slice to pricing/briefs/price-model-apis-s<N>.md (writing briefs there is allowed) and start one Sonnet
  researcher per slice, one Bash call each:
  `<workdir>/pricing/spawn.sh sonnet price-model-apis-s1 briefs/price-model-apis-s1.md 3.5`
  YOUR QUOTA: at most 5 Sonnet researchers (cap 3.5 each) and at most 2 Haiku clerks (cap 0.8 each):
  `<workdir>/pricing/spawn.sh haiku price-model-apis-h1 briefs/price-model-apis-h1.md 0.8`
  The spawn limits are shared by all six areas, so never exceed your quota, and never reuse a name (a used name
  is refused). Names must start with "price-model-apis-". Never use the Task tool or background agents.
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
- Wait with `<workdir>/pricing/wait.sh price-model-apis-s1 price-model-apis-s2 ...` (one Bash call, set the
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
- Your final reply is the text of pricing/reports/price-model-apis.md.
