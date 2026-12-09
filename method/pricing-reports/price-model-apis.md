# price-model-apis: area report (L7 model APIs and gateways, L8 inference servers, L9 model artifacts)

Lead: price-model-apis (Opus). Date: 2026-12-08.

**Acceptance is met:**
- All 45 product pages have a "## Pricing" section. Each has the "Checked 2026-12-08" line and all six bold lines,
  and sits before "## Sources", which is intact.
- No page shrank. A python check compared every page against pricing/wiki-before-pricing.tgz: 0 pre-pass lines
  were lost on all 45 pages.
- [[ai-stack/compare/pricing-l7-l9]] is written. It has the meters table (all 45 products), the S1-S4 scenario
  table with Workings, the fine print with quotes, and links to the hub and the glossary.
- Every link resolves except [[ai-stack/pricing]] and [[ai-stack/meters-glossary]], which the lead writes.

## Coverage
Evidence-quality codes:
- **V** = VERIFIED: the rate was read today on the vendor's own page, docs or price API.
- **V+A** = VERIFIED plus one VERIFIED-ARCHIVE history point.
- **V (licence)** = the licence text was read today. Nothing else on the page is a price.
- **V / partly UNV** = VERIFIED, but some rows are UNVERIFIED.

| product | has Pricing section | evidence quality | pricing URL |
|---|---|---|---|
| openai-api | yes | V. Reasoning tokens billed as output: UNV | https://platform.openai.com/docs/pricing (.md) |
| openai-responses-api | yes | V | https://platform.openai.com/docs/pricing |
| openai-assistants-api | yes | V. Sunset 2026-08-26, no live price | https://platform.openai.com/docs/deprecations |
| gpt-models | yes | V | https://platform.openai.com/docs/pricing |
| azure-ai-foundry-models | yes | V, read from the Azure Retail Prices API because the page cells need JavaScript. Third-party models UNV | https://azure.microsoft.com/en-us/pricing/details/azure-openai/ |
| amazon-bedrock | yes | V, read from the page's own awsstatic price JSON, US East | https://aws.amazon.com/bedrock/pricing/ |
| anthropic-api | yes | V | https://docs.claude.com/en/docs/about-claude/pricing |
| claude-models | yes | V | same |
| gemini-api | yes | V | https://ai.google.dev/gemini-api/docs/pricing |
| gemini-models | yes | V | same |
| vertex-ai | yes | V for Global rows. Regional Claude rates and GSU throughput: UNV | https://cloud.google.com/vertex-ai/generative-ai/pricing |
| gemma | yes | V (licence) | https://ai.google.dev/gemma/terms |
| groqcloud | yes | V / partly UNV (plan fee, free credits) | https://console.groq.com/docs/models (groq.com/pricing no longer lists rates) |
| cerebras-inference | yes | V | https://www.cerebras.ai/pricing |
| fireworks-ai | yes | V / partly UNV (batch, Fast tiers) | https://fireworks.ai/pricing |
| together-ai | yes | V / partly UNV (provisioned throughput, batch; column order inferred) | https://www.together.ai/pricing |
| mistral-api | yes | V standard rates. Batch and Priority rates: UNV (need JavaScript) | https://docs.mistral.ai/inference/pricing |
| mistral-models | yes | V (licence) | https://docs.mistral.ai/getting-started/models/ |
| deepseek-models | yes | V+A | https://api-docs.deepseek.com/quick_start/pricing |
| qwen | yes | V (licence) | https://huggingface.co/Qwen |
| llama-models | yes | V (licence) | https://www.llama.com/llama4/license/ |
| openrouter | yes | V | https://openrouter.ai/pricing, https://openrouter.ai/docs/faq.md |
| litellm | yes | V (contact sales) | https://docs.litellm.ai/docs/enterprise |
| portkey | yes | V (docs table). The pricing page now redirects to Palo Alto Networks | https://docs.portkey.ai/docs/product/product-feature-comparison.md |
| cloudflare-ai-gateway | yes | V+A | https://developers.cloudflare.com/ai-gateway/reference/pricing/ |
| hf-inference-providers | yes | V+A | https://huggingface.co/docs/inference-providers/pricing |
| hugging-face-hub | yes | V+A (added in review) | https://huggingface.co/pricing |
| tgi | yes | V (licence + Endpoints price) | https://huggingface.co/pricing |
| nvidia-nim | yes | V | https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html |
| ollama | yes | V | https://ollama.com/pricing |
| ray-serve | yes | V in Anyscale Credits. Credit-to-USD conversion: UNV | https://www.anyscale.com/pricing |
| nvidia-dynamo, tensorrt-llm, triton-inference-server, vllm, sglang, kserve, llama-cpp, localai, mlx-lm | yes | V (licence from the repo LICENSE file) | the repo LICENSE files |
| gguf, safetensors, onnx, lora-adapters, quantization-formats | yes | V (licence). Tool licences for quantization-formats: UNV except GPTQModel | the repo LICENSE files + Transformers docs |

## METERS LIST (for the glossary)
| meter | vendor's name for it | products |
|---|---|---|
| input tokens | "Input" / "Base input tokens" / "Input price" / "CACHE MISS" | all L7 APIs, claude/gpt/gemini-models, ollama |
| output tokens (including reasoning) | "Output" / "Output price (including thinking tokens)" | all L7 APIs |
| cache read | "Cached input" / "Cache hits and refreshes" / "Context caching price" / "(cached)" / "CACHE HIT" | openai, anthropic, gemini, vertex, bedrock, azure, fireworks, together, mistral, deepseek, groq (50% off). Cerebras bills cache reads at the full input rate |
| cache write | "Cache writes (30 min / 12 hr)" (OpenAI); "5m cache writes / 1h cache writes" (Anthropic); Vertex cache write from 2027-01-12 | openai-api, anthropic-api, vertex-ai |
| cache storage | "$1.00 / 1,000,000 tokens per hour" | gemini-api (explicit caching) |
| context band | "Short context (≤272K) / Long context (>272K)"; "prompts over 100,000 tokens" | openai-api, azure; anthropic-api (Haiku 5.5), openrouter |
| service tier | Batch / Flex / Priority / Fast mode / Ultrafast / Spot / Scale | openai, anthropic (fast mode), gemini, vertex, bedrock, azure, fireworks, groq (flex), mistral |
| time-of-day price | PEAK / OFF-PEAK | deepseek-models, ollama |
| regional uplift | "Regional processing (data residency) ... 10% uplift"; `inference_geo` 1.1x; Data Zone; Geo profile; regional endpoint | openai, anthropic, azure, bedrock, vertex, mistral |
| private-inference uplift | "Private Inference incur a 40% uplift" | openai-api |
| web search per 1k | "Web search" ($10 per 1k); "Web Search ... per 1K Tool Calls" ($12); "per 1,000 successful requests" | openai, anthropic, bedrock, deepseek |
| grounding per 1k | "Grounding with Google Search / Maps / your data" | gemini-api, vertex-ai |
| file search | "File search Tool call" per 1k; "File search Storage" per GB per day | openai-responses-api |
| container / sandbox time | "per 20-minute session per container" (OpenAI); "container hour" (Anthropic); "per session (60 minutes)" (Together) | openai-responses-api, anthropic-api, together-ai |
| agent session time | "session-hour" | anthropic-api (Managed Agents) |
| tool overhead tokens | "Tool use system prompt tokens" | anthropic-api |
| reserved capacity | "Provisioned Throughput" per model unit-hour; "PTU" hour; "GSU" hour; "Reserved Tier"; "Reserved Throughput" | bedrock, azure, vertex, together, fireworks |
| dedicated GPU time | "per GPU-hour" / "per GPU-second" / "AC /hr" / Endpoints hourly price | fireworks, together, ray-serve (Anyscale), hugging-face-hub, tgi |
| fine-tuning tokens | "Supervised Fine-Tuning" per 1M; "Serverless Training API" prefill/sample/train per 1M; per-job "Minimum charge" | together-ai, fireworks-ai (OpenAI: closed to new users) |
| media units | per minute / per hour of audio; per 1M characters; per 1,000 pages; per image or video | openai, gemini, groq, mistral, together, deepseek |
| credit-purchase fee | "5.5% ($0.80 minimum)" card, 5% crypto; Unified Billing 5% | openrouter, cloudflare-ai-gateway |
| BYOK fee | "BYOK ... free allowance measured by list-price inference cost" | openrouter |
| gateway requests | "Requests per Month" + overage per 100K | portkey |
| log data | logs stored (count); GB ingested; GB-month stored | cloudflare-ai-gateway |
| included credits | "included inference credits" / "usage credits" | hf-inference-providers, ollama |
| seat | "per user per month" | hugging-face-hub, ollama (Team) |
| repo storage | "per TB-month" (public / private) | hugging-face-hub |
| software licence per GPU | "$ / GPU" per year; "$1 / hour / GPU + CSP Instance Cost(s)" | nvidia-nim (AI Enterprise) |
| guardrails text unit | "Text unit (1,000 characters)" | amazon-bedrock |
| spend cap per tier | monthly usage limit; Prepay balance tier | openai, anthropic, gemini |
| licence threshold | MAU / revenue clauses (700M MAU; 100M MAU or US$20M per month; Model-as-a-Service clause) | llama-models, qwen, mistral-models |

## Errors fixed in review
1. **Missing or mislabelled bold lines (3 pages).** gemma had "**Modifiers (licence terms...)**:"; llama-models
   and qwen had "**Tier gates (...)**:". All three were renamed to the exact labels, and the content was kept.
2. **Table rows without an evidence label (11 L8 pages).** These were the "GPU underneath" pointer rows. Their
   evidence cell is now UNVERIFIED with a pointer to L14.
3. **Wrong link slug (my brief's error).** The brief said `[[ai-stack/layers/l14-compute]]`; the real page is
   `l14-compute-infrastructure`. Fixed on llama-models, qwen and the others that used it.
4. **Unescaped `|` inside wikilinks in table rows (10 pages).** These broke the tables. Fixed on amazon-bedrock,
   anthropic-api, openai-assistants-api, tgi, gemma, gpt-models, hugging-face-hub, llama-models, mistral-models
   and qwen.
5. **Price history added on hugging-face-hub.** In the Dec 2025 snapshot, Enterprise was "Starting at $50 per user
   per month". It is "$500 /month per user" today. Read by the lead from the Wayback snapshot (VERIFIED-ARCHIVE).
6. **Spot checks against the live pages: all matched.** At least 2 rates per researcher were checked:
   - s1: OpenAI gpt-6.2-astra $8 / $40 / $0.40; gpt-6-luna; file search $2.50 per 1k calls; 10% residency uplift.
   - s2: Anthropic Fable 5.2 $8 / $10 / $16 / $0.20 / $40; Haiku 5.5 at both bands; `inference_geo` 1.1x; Gemini
     4 Carbon $4 / $20 / $0.20; 2.5 Flash-Lite $0.10 / $0.40 / $0.01.
   - s3: DeepSeek peak and off-peak, all six numbers; Mistral Large 4 $0.7 / $0.07 / $2.1; Ministral 3B; Groq
     gpt-oss-120b $0.33 / $0.71; Fireworks Kimi K3 $3.00 / $0.30 / $15.00.
   - s4: OpenRouter 5.5% ($0.80 minimum) and the $25,000 BYOK allowance; HF PRO $9 and Team $20; Cloudflare
     Unified Billing 5%.
   - s5: Ollama Pro $20 and gpt-oss:120b $0.15 / $0.014 / $0.60; NVIDIA $4,500 per GPU and $1 per hour per GPU.
7. **Every scenario number was recomputed by script.** All 26 L7 model rows plus the gateway multipliers match
   the researcher reports.
8. **Two non-verbatim quotes on the compare page.** The NVIDIA quote and two OpenRouter quotes were corrected to
   the exact text.
9. **Flagship choice checked.** On Gemini, Carbon ($4 / $20) is the highest-priced current model. Argon has the
   same price but is deprecated 2026-12-15.

## UNVERIFIED items (carried on the pages)
- **OpenAI:** whether reasoning tokens bill as output (not restated on the page); rate limits for the higher
  tiers; ZDR and SSO gates.
- **Anthropic:** the deposit that unlocks each tier (not published; tiers move "based on usage history and account
  standing"); ZDR and SSO gating.
- **Gemini:** free-tier RPM / RPD. **Vertex:** per-region Claude rates; GSU throughput per model.
- **Vertex vs Anthropic Opus 5.5 batch price:** Vertex lists $2.50 / $12.50, Anthropic lists $2 / $10. Unresolved;
  this may be a page error or a real difference.
- **Bedrock:** GPT-6 per-token rates; free tier; AgentCore. **Azure:** third-party model rates; Priority rates;
  how Claude on Foundry is billed.
- **Groq:** Developer plan fee; free-plan credits; 250K TPM (models page) vs 8K TPM (rate-limits page).
- **Fireworks:** batch discount; Fast / Ultra-fast rates. **Together:** provisioned-throughput rate; batch discount;
  the column order is inferred. **Mistral:** batch / priority per-model rates; fine-tuning; licence text for
  Medium 3.5 and Devstral 2.
- **Cerebras:** minimum credit purchase; dedicated endpoint price.
- **OpenRouter:** unit of the web-search fee. **Portkey:** feature gates (the check marks did not render).
  **Cloudflare:** Workers Paid fee and Guardrails token rate.
- **HF Inference Providers:** per-model rates and rate limits.
- **Anyscale:** credit-to-USD conversion. **NVIDIA:** whether AI Enterprise covers Dynamo, Triton and TRT-LLM;
  Developer Program credits.
- **Others:** managed-KServe prices; the Gemma Prohibited Use Policy text; the Llama 4 AUP text.
- **Price history:** not established for most URLs. The clerks got snapshot timestamps for all 27 URLs, but
  archive.org refused or rate-limited the CDX and snapshot fetches. Most snapshots are JavaScript shells. Only
  these histories are established: HF Hub, DeepSeek, Cloudflare, HF Inference Providers and Ollama (structure).

## Agents and cost
| agent | model | cap | cost | outcome |
|---|---|---|---|---|
| price-model-apis-s1 (OpenAI, Azure, Bedrock: 6 pages) | sonnet | $3.5 | $1.35 | all 6 written |
| price-model-apis-s2 (Anthropic, Google: 6 pages) | sonnet | $3.5 | $1.53 | all 6 written |
| price-model-apis-s3 (fast and open-model APIs, open-weight families: 9 pages) | sonnet | $3.5 | $2.31 | all 9 written |
| price-model-apis-s4 (gateways, HF: 7 pages) | sonnet | $3.5 | $1.45 | all 7 written |
| price-model-apis-s5 (L8 servers, L9 formats: 17 pages) | sonnet | $3.5 | $0.93 | all 17 written |
| price-model-apis-h1 (Wayback, 14 API URLs) | haiku | $0.8 | $0.20 | URLs resolve; snapshots listed; no content diff (archive.org unreachable) |
| price-model-apis-h2 (Wayback, 13 gateway, server and licence URLs) | haiku | $0.8 | $0.04 | same |
| **subtotal (agents)** | | | **$7.81** | |
| lead (this agent) | opus | $8 | about $2.9 at report time | review, fixes, compare page, report |

## Follow-ups
- **Wayback diffs.** Re-run them from a network where web.archive.org answers. Use `https://web.archive.org/web/<ts>id_/<url>`
  and prefer the markdown sources: platform.openai.com/docs/pricing.md, openrouter.ai/pricing.md and the
  ai.google.dev .md.txt page. The h1 and h2 reports list the snapshot timestamps to use.
- **Redirects to record.**
  - openai.com/api/pricing now goes to /business/pricing; the docs are at developers.openai.com/api/docs/pricing.
  - docs.claude.com now goes to platform.claude.com; anthropic.com/pricing to claude.com/pricing.
  - ai.google.dev pricing now goes to aistudio.google.com/docs/pricing; Vertex to cloud.google.com/model-garden/pricing.
  - llama.com/llama4/license now goes to dev.meta.ai/llama/llama4/license.
  - ai.google.dev/gemma/terms now goes to gemma.ai/resources/terms.
- **Portkey is now Prisma AIRS AI Gateway** (Palo Alto Networks). The Portkey page body and the vendor page
  still say "unknown". The researcher only added the evidence inside the Pricing section.
- **Cloudflare AI Gateway:** the Capabilities section still says "Pricing and BYOK pages not read". It is outside
  the Pricing section, so it was not edited.
- **Resolve the Vertex vs Anthropic Opus 5.5 batch price difference.**
- **Price S3 on provisioned capacity.** This needs PTU, GSU and model-unit throughput per model (Azure, Vertex,
  Bedrock).
- **Read the remaining fine print:** Mistral Batch / Priority tabs (need JavaScript), the Fireworks batch page,
  Together provisioned throughput, the Groq plans page, the Anthropic tier deposit (Console), and the Gemma and
  Llama acceptable-use policies.
- **Gateway comparison:** price an open model routed through HF Inference Providers so the gateway scenario has
  a real provider row.
