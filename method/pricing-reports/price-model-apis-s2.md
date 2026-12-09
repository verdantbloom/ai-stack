# price-model-apis-s2 report (Anthropic + Google), checked 2026-12-08

Pages written (each has "## Pricing" before "## Sources", sources appended): anthropic-api, claude-models, gemini-api, gemini-models, vertex-ai, gemma.

## Per product
| product | pricing URL | evidence quality |
|---|---|---|
| anthropic-api | https://docs.claude.com/en/docs/about-claude/pricing (markdown text, canonical platform.claude.com/docs/en/about-claude/pricing); https://docs.claude.com/en/api/rate-limits | VERIFIED, all rates read live. No deposit-to-tier table found on the rate-limits page (tiers are by "usage history and account standing"); only spend caps Start $500 / Build $1,000 / Scale $200,000. |
| claude-models | same as above (compact table, links to anthropic-api) | VERIFIED |
| gemini-api | https://ai.google.dev/gemini-api/docs/pricing, https://ai.google.dev/gemini-api/docs/rate-limits (.md.txt) | VERIFIED. Tier prepay thresholds ($5 / $100 / $1,000) read. Free-tier RPM/RPD per model NOT extracted. |
| gemini-models | same pricing page | VERIFIED |
| vertex-ai | https://cloud.google.com/vertex-ai/generative-ai/pricing?hl=en and https://cloud.google.com/model-garden/partner-models/pricing?hl=en (server-rendered HTML converted to text) | VERIFIED for Global rows; per-region Claude numbers NOT read (page has a region selector); Provisioned Throughput GSU rates read, but GSU throughput per model not read. |
| gemma | https://ai.google.dev/gemma/terms, https://ai.google.dev/gemma/docs/gemma_4_license, Gemini API pricing page | VERIFIED. NOTE: the brief says Gemma is not Apache; today's page says Gemma 4 = Apache License 2.0, Gemma 1-3 = Gemma Terms of Use (modified 2026-04-01). Prohibited Use Policy text not read. |

## Scenarios (CALCULATED, USD, Global/US list price, no caching unless stated)
Tool calls: no per-call fee on client tools for any of these; tool-use system prompt adds 286 input tokens per request on the 5.5 Claude models (ignored). Gemini: no per-call fee for function calling; Google Search grounding only if enabled ($14 per 1,000 queries after 5,000 free per month) - not included.

### anthropic-api (Claude API)
Rates: Fable 5.2 $8 in / $40 out / $0.20 cache read per 1M (5m write $10, 1h write $16); Haiku 5.5 (prompts <=100K) $0.10 / $0.50 / $0.01 (5m write $0.125, 1h write $0.20). Each S1 prompt is 60k (<100k) so Haiku low rate applies.
| scenario | Fable 5.2 (flagship) | Haiku 5.5 (cheapest) |
|---|---|---|
| S1 | 0.06 x 8 + 0.008 x 40 = 0.48 + 0.32 = **$0.80** | 0.06 x 0.10 + 0.008 x 0.50 = 0.006 + 0.004 = **$0.010** |
| S2 | 0.5 x 8 + 0.5 x 0.20 + 0.1 x 40 = 4.00 + 0.10 + 4.00 = **$8.10** | 0.5 x 0.10 + 0.5 x 0.01 + 0.1 x 0.50 = 0.05 + 0.005 + 0.05 = **$0.105** |
| S3 no cache | 360 x 8 + 48 x 40 = 2,880 + 1,920 = **$4,800** | 360 x 0.10 + 48 x 0.50 = 36 + 24 = **$60.00** |
| S3 80% cache reads | 72 x 8 + 288 x 0.20 + 1,920 = 576 + 57.60 + 1,920 = **$2,553.60** | 72 x 0.10 + 288 x 0.01 + 24 = 7.20 + 2.88 + 24 = **$34.08** |
| S4 | (20 x 8 + 2 x 40) + S3 = 240 + 4,800 = **$5,040** | (20 x 0.10 + 2 x 0.50) + 60 = 3 + 60 = **$63.00** |
No seat fees on the API. Batch would halve these (not shown). Opus 5.5 ($4 / $20) middle: S1 = 0.24 + 0.16 = $0.40.

### gemini-api (Gemini Developer API paid tier)
Rates: Gemini 4 Carbon $4.00 in / $20.00 out / $0.20 cached (implicit); Gemini 2.5 Flash-Lite (cheapest listed) $0.10 / $0.40 / $0.01 cached. (Gemini 3.5 Flash-Lite, a newer cheap model: $0.30 / $2.50 / $0.03.)
| scenario | Gemini 4 Carbon | Gemini 2.5 Flash-Lite |
|---|---|---|
| S1 | 0.06 x 4 + 0.008 x 20 = 0.24 + 0.16 = **$0.40** | 0.06 x 0.10 + 0.008 x 0.40 = 0.006 + 0.0032 = **$0.0092** |
| S2 | 0.5 x 4 + 0.5 x 0.20 + 0.1 x 20 = 2.00 + 0.10 + 2.00 = **$4.10** | 0.05 + 0.005 + 0.04 = **$0.095** |
| S3 no cache | 360 x 4 + 48 x 20 = 1,440 + 960 = **$2,400** | 36 + 19.20 = **$55.20** |
| S3 80% cache | 72 x 4 + 288 x 0.20 + 960 = 288 + 57.60 + 960 = **$1,305.60** | 7.20 + 2.88 + 19.20 = **$29.28** |
| S4 | (20 x 4 + 2 x 20) + 2,400 = 120 + 2,400 = **$2,520** | (2 + 0.80) + 55.20 = **$58.00** |
Carbon is not on the Free tier. Cache write: no write fee on Gemini 4 Developer API (implicit). Explicit-cache storage on Flash-Lite $1.00 / 1M tokens per hour (not used here).

### vertex-ai (Global endpoint)
Gemini 4 Carbon on Vertex Global = $4.00 / $20.00 / $0.20 cache read from 2026-12-01 (same as Gemini API) -> same figures as the Carbon column above ($0.40 / $4.10 / $2,400 / $1,305.60 / $2,520). Cheapest Gemini row read: Gemini 3.5 Flash-Lite $0.30 / $2.50 / $0.03: S1 = 0.018 + 0.020 = **$0.038**; S2 = 0.15 + 0.015 + 0.25 = **$0.415**; S3 = 108 + 120 = **$228.00** (80% cache: 21.60 + 8.64 + 120 = **$150.24**); S4 = (6 + 5) + 228 = **$239.00**.
Claude on Vertex (Google managed, Global): Fable 5.2 and Haiku 5.5 rates equal the Anthropic page, so the Fable / Haiku columns of the Claude API table apply. Regional / multi-region endpoints: +10 percent per Anthropic page (numbers on the Vertex regional selector not read). Provisioned Throughput is not scenario-priceable without GSU throughput per model (n/a).

### claude-models, gemini-models, gemma
n/a as products (L9); see the L7 figures. Gemma 4 hosted on Gemini API: Free tier only, paid "Not available" - S1-S4 n/a.

## METERS list
| meter as vendor names it | function it measures | products |
|---|---|---|
| Base input tokens / Output tokens (per MTok) | prompt processed / text generated (incl. thinking) | anthropic-api, claude-models |
| 5m cache writes / 1h cache writes / Cache hits and refreshes | prompt-prefix storage and reuse | anthropic-api, claude-models, vertex-ai (Claude) |
| Batch input / Batch output (50 percent) | async processing | anthropic-api, gemini-api, vertex-ai |
| Fast mode input/output | speed premium (2x) | anthropic-api |
| inference_geo "us" multiplier (1.1x) | data residency | anthropic-api |
| Prompt length over 100,000 tokens (Haiku 5.5) | long-context repricing per request | anthropic-api, vertex-ai |
| Web search per 1,000 searches ($10) | live search call | anthropic-api |
| Code execution container hour ($0.05, 1,550 free hours/month) | sandbox runtime | anthropic-api |
| Tool use system prompt tokens (286-497) / tool definition tokens | tool-calling overhead | anthropic-api |
| Session-hour ($0.08, running only) | managed agent runtime | anthropic-api (Managed Agents) |
| Claude Consumption Unit ($0.01) | marketplace invoicing unit | anthropic-api (AWS / Foundry) |
| Input price / Output price (including thinking tokens) per 1M | prompt / generation | gemini-api, gemini-models, vertex-ai |
| Context caching price + storage "$1.00 / 1,000,000 tokens per hour" | cache hit and cache retention | gemini-api (Flash-Lite), vertex-ai (cache write from 2027-01-12) |
| Batch / Flex / Priority tiers | latency vs price | gemini-api, vertex-ai |
| Grounding with Google Search ($14 per 1,000 queries after 5,000 free/month; 2.5: $35 per 1,000 grounded prompts) | search query run | gemini-api, vertex-ai |
| Grounding with Google Maps ($14 / 1,000 queries) | map query | gemini-api, vertex-ai |
| Grounding with your data ($2.50 / 1,000 prompts) | enterprise data retrieval | vertex-ai |
| File search embeddings ($0.15 / 1M tokens) | indexing documents | gemini-api |
| GSU (generative AI scale unit) per hour, by commit term | reserved throughput | vertex-ai |
| Tuned model endpoint 1.5x in non-global | custom models | vertex-ai |
| Audio $/min (Live) | real-time audio | gemini-models, gemini-api |
| Apache-2.0 / Gemma Terms of Use | licence | gemma |

## UNVERIFIED
- Anthropic: dollar deposit that unlocks each tier (not on the rate-limits page); thinking tokens billed as output (not stated on pricing page); ZDR/SSO/audit-log gating.
- Gemini API: free-tier RPM/RPD limits per model; Wayback comparisons.
- Vertex: per-region Claude rates; GSU throughput; why Opus 5.5 batch is $2.50 / $12.50 on Vertex vs $2 / $10 on Anthropic (possible page error or real difference); Google Cloud new-customer credits; whether Gemini 4 rates differ above 200K (page shows one rate).
- Gemma: Prohibited Use Policy text; hosted GPU price for Gemma on Vertex.
- Price history: archive.org availability API worked, but the snapshot pages and CDX endpoint could not be fetched from this environment (curl exit 7). Closest snapshots: Anthropic http://web.archive.org/web/20251119183815/https://docs.claude.com/en/docs/about-claude/pricing (no later snapshot returned for 20260308/0608/0908 probe of 20260908); Gemini http://web.archive.org/web/20251209031712/https://ai.google.dev/gemini-api/docs/pricing. Rates not compared. Only history recorded is what the current pages themselves state (Sonnet 5 $2/$10 made permanent; Gemini 3.8/3.6 Flash intro price doubling 2027-01-01; Carbon $2/$10 promo ended 2026-11-30; Argon deprecated 2026-12-15).

## Follow-ups
- Retry Wayback comparison from a network that reaches web.archive.org (Anthropic, Gemini, Vertex URLs).
- Read Vertex regional selector values for Claude and the GSU throughput table.
- Read Gemma Prohibited Use Policy and Gemma free-tier limits.
- Check Anthropic Console for the deposit-per-tier mapping (docs list only caps).
- Anthropic: Opus 5.5 is cheaper than Opus 5 ($4 / $20 vs $5 / $25) - confirm not a typo in compare page.
- Wiki claim in anthropic-api "Limits and gotchas" ("Opus 5.5 $4/$20; Fable 5.2 $8/$40") matches the page today.
