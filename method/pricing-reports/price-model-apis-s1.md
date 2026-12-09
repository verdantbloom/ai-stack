# price-model-apis-s1 report (2026-12-08)

All six pages now have a "## Pricing" section and new Sources bullets: openai-api, openai-responses-api, openai-assistants-api, gpt-models, azure-ai-foundry-models, amazon-bedrock. No agents started.

## Per product
| product | pricing URL | evidence quality |
|---|---|---|
| openai-api | https://platform.openai.com/docs/pricing.md (also rate-limits.md, deprecations.md) | VERIFIED (markdown read live). Reasoning-token billing as output: UNVERIFIED on page. |
| openai-responses-api | same pricing.md | VERIFIED; tokens link to openai-api |
| openai-assistants-api | pricing.md + deprecations.md | VERIFIED shutdown 2026-08-26 (listed under Past deprecations); no live price exists |
| gpt-models | pricing.md | VERIFIED rates; gpt-oss Apache-2.0 per README already on page; hosted gpt-oss price on OpenAI not read |
| azure-ai-foundry-models | https://azure.microsoft.com/en-us/pricing/details/azure-openai/ (the brief's ai-foundry-models URL: 404) | Page cells are "$-" without JS; numbers from Azure Retail Prices API (prices.azure.com, serviceName 'Foundry Models', eastus) = VERIFIED vendor API. Only GPT-6.2 / GPT-6 Luna / PTU meters read. |
| amazon-bedrock | https://aws.amazon.com/bedrock/pricing/ | Page HTML has `priceOf!` placeholders; resolved from the page's own awsstatic JSON (US East N. Virginia) = VERIFIED (page data endpoint). GPT-5.6/GPT-6 per-token rates on Bedrock not present: UNVERIFIED. |

## Scenarios (L7 APIs; CALCULATED from VERIFIED rates; no caching in S1; Standard, short context)
Flagship = gpt-6.2-astra ($8.00 in / $40.00 out / $0.40 cached per 1M). Cheapest current text = gpt-6-luna ($0.10 / $0.50 / $0.01). (Older gpt-5-nano is $0.05 / $0.40 / $0.005 and still listed.) Tool fees: OpenAI hosted tools bill only if used; S1's 20 tool calls are assumed to be client-side function calls (no per-call fee). If they were web search: 20 x $10.00 / 1000 = $0.20 extra.

### OpenAI API / Responses API (same rates; Assistants: n/a, shut down 2026-08-26)
- S1 astra: 0.06M x 8.00 + 0.008M x 40.00 = 0.48 + 0.32 = **$0.80**. luna: 0.06 x 0.10 + 0.008 x 0.50 = 0.006 + 0.004 = **$0.010**.
- S2 astra: 0.5 x 8.00 + 0.5 x 0.40 + 0.1 x 40.00 = 4.00 + 0.20 + 4.00 = **$8.20** (30-min cache write rate $10.00 / 1M, 12h $20.00 / 1M ignored). luna: 0.5 x 0.10 + 0.5 x 0.01 + 0.1 x 0.50 = 0.05 + 0.005 + 0.05 = **$0.105** (write $0.125 / $0.25).
- S3 (360M in + 48M out) astra: 360 x 8.00 + 48 x 40.00 = 2,880 + 1,920 = **$4,800**; with 80% cache read (288M cached + 72M uncached): 72 x 8.00 + 288 x 0.40 + 1,920 = 576 + 115.2 + 1,920 = **$2,611.20**. luna: 360 x 0.10 + 48 x 0.50 = 36 + 24 = **$60.00**; cached: 72 x 0.10 + 288 x 0.01 + 24 = 7.2 + 2.88 + 24 = **$34.08**.
  (Check: 200 sessions x 30 days = 6,000 sessions x 60k = 360M in, x 8k = 48M out. OK.)
- S4 (20M in + 2M out team, plus S3 no-cache): team astra: 20 x 8.00 + 2 x 40.00 = 160 + 80 = $240; total **$5,040**. luna: 20 x 0.10 + 2 x 0.50 = 3.00; total **$63.00**. No seat fee on the API.
- Batch (50%) halves these where the workload allows it (e.g. S3 astra $2,400); Fast 2x.

### Amazon Bedrock (US East, Global cross-region profile = list; Geo profile +10%)
Models: flagship Claude Fable 5.2 ($8 / $40 per 1M, cache read $0.2), cheapest Claude Haiku 5.5 ($0.1 / $0.5, cache read $0.01). Also Amazon Nova Micro ($0.035 / $0.14, cache read $0.00875) as cheapest text.
- S1 Fable 5.2: 0.06 x 8 + 0.008 x 40 = **$0.80**; Haiku 5.5: 0.06 x 0.1 + 0.008 x 0.5 = **$0.010**; Nova Micro: 0.06 x 0.035 + 0.008 x 0.14 = 0.0021 + 0.00112 = **$0.00322**.
- S2 Fable 5.2: 0.5 x 8 + 0.5 x 0.2 + 0.1 x 40 = 4 + 0.1 + 4 = **$8.10**; Haiku 5.5: 0.05 + 0.005 + 0.05 = **$0.105**; Nova Micro: 0.5 x 0.035 + 0.5 x 0.00875 + 0.1 x 0.14 = 0.0175 + 0.004375 + 0.014 = **$0.0359**.
- S3 Fable 5.2: 2,880 + 1,920 = **$4,800**; cached: 72 x 8 + 288 x 0.2 + 1,920 = 576 + 57.6 + 1,920 = **$2,553.60**. Haiku 5.5: 36 + 24 = **$60.00**; cached 7.2 + 2.88 + 24 = **$34.08**. Nova Micro: 360 x 0.035 + 48 x 0.14 = 12.6 + 6.72 = **$19.32**; cached: 72 x 0.035 + 288 x 0.00875 + 6.72 = 2.52 + 2.52 + 6.72 = **$11.76**.
- S4: Fable 5.2 team 20 x 8 + 2 x 40 = 240, total **$5,040**; Haiku 5.5: 2 + 1 = 3, total **$63.00**; Nova Micro: 0.7 + 0.28 = 0.98, total **$20.30**.
- Geo/in-region profile: multiply by 1.10. Bedrock Web Search $12 per 1K calls would add $0.24 per S1 if the 20 calls were searches.

### Azure Foundry Models (GPT, East US, Global Standard = OpenAI list; Data Zone +10%)
Same token rates as OpenAI, so S1-S4 = OpenAI figures above (astra $0.80 / $8.20 / $4,800 / $5,040; luna $0.010 / $0.105 / $60.00 / $63.00). Data Zone astra: x1.10 (8.8 / 44.0 / 0.44) e.g. S1 = 0.06 x 8.8 + 0.008 x 44 = 0.528 + 0.352 = **$0.88**. Provisioned alternative for S3: $1.0 per PTU-hour Global (CALCULATED $720 per PTU per 30 days); PTU count needed depends on model throughput, not computed.

## METERS
| meter (vendor's name) | function it measures | products |
|---|---|---|
| Input / Output / Cached input / Cache writes (30 min, 12hr) per 1M tokens | prompt read, generation, cache read, cache write | openai-api, responses, gpt-models, azure |
| Short context (≤272K) vs Long context (>272K) | context size band, whole request | openai-api, azure |
| Standard / Batch / Flex / Fast (was Priority) / Ultrafast | latency-vs-price service tier | openai-api; Bedrock has Standard / Priority (+75%) / Flex (-50%) / Batch (-50%); Azure Standard / Flex / Priority |
| Regional processing uplift (+10%) | data residency | openai-api (+10% on models released from 2026-03-05), azure Data Zone (+10%), bedrock Geo/In-region profile (+10%) |
| Web search per 1k calls | each search call | openai-api/responses ($10.00); bedrock Web Search ($12 per 1K Tool Calls) |
| File search tool call per 1k; file search storage per GB-day | retrieval query; stored vectors | openai-api/responses ($2.50; $0.10 / GB-day, 1 GB free) |
| Container per 20-minute session (1/4/16/64 GB) | code sandbox time, 5-minute minimum | openai-api/responses |
| Image tokens (gpt-image) / audio tokens (realtime) / per minute (GPT-Live, transcription) / per 1M characters (tts-1) | media input/output | openai-api |
| Provisioned: per hour per model unit; per hour per 1K TPM (Reserved Tier); per PTU-hour | reserved capacity | bedrock (Nova $60.5 / hour / unit no commit; Claude Reserved Tier), azure ($1.0 / $1.1 / $2.0 PTU-hour) |
| Text unit (1,000 characters) | Guardrails content scanning | bedrock |
| GB-month raw data; per 1,000 Retrieve calls | Knowledge Base index and retrieval | bedrock |
| Per 1,000 requests (Intelligent Prompt Routing) | routing decision | bedrock |
| Monthly usage limit per tier (Free $100, Build $500, Launch $5,000, Grow $200,000) | spend cap | openai-api |

## Bedrock / Azure vs first-party
- Claude on Bedrock Global profile = Anthropic API list (Sonnet 5.5 $2 / $10; Haiku 5.5 $0.10 / $0.50; Fable 5.2 $8 / $40; cache read same), Geo profile +10%, matching Anthropic's own regional premium. Bedrock batch is N/A on the newest models (Opus 5 batch exists).
- GPT on Azure Global Standard = OpenAI API list; Data Zone +10%; Flex = 50%. Batch 50% of Global Standard per Azure page text.
- OpenAI's own page states "Regional processing (data residency) endpoints are charged a 10% uplift".

## UNVERIFIED
- OpenAI: reasoning tokens billed as output (not restated on page); free-tier model coverage; ZDR/SSO gates; Build-tier TPM for non-Astra models, higher tiers' RPM/TPM not transcribed.
- Bedrock: GPT-5.6 / GPT-6 per-token rates (page data had only gpt-oss for OpenAI; page notes mention promos); free tier; AgentCore (not on page); quotas.
- Azure: Claude on Foundry billing; third-party per-token rates; Priority rates; reservation unit semantics ("1/Hour" string on 260 / 2652 values); free account terms; Wayback history.
- Wayback: OpenAI snapshots are JS shells; AWS snapshot uses placeholders; Azure CDX unreachable (curl exit 7). Price history is effectively not established for any of the three pages.

## Follow-ups
- Re-run Bedrock resolution against an old awsstatic JSON if Wayback has one, to get real price history.
- Read Azure PTU throughput per model (tokens/min per PTU) to price S3 on provisioned.
- Read OpenAI Reserved Tier / Scale Tier docs (contact sales) and full rate-limit table per tier.
- Check Bedrock OpenAI GPT-6 pricing via the AWS docs or the Pricing API (service code AmazonBedrockFoundationModels, other regions).
- Note: Anthropic pricing page also read (comparison only); the anthropic-api page belongs to another researcher.
