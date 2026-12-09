# price-platforms-s2 report (2026-12-08)
Pages edited (Pricing section added before Sources, sources appended): claude-managed-agents, openai-agents-api, mistral-agents-api, langgraph-platform, letta-cloud, crewai-amp. Full tables and quotes are on the pages; this is the summary.
Model assumption for scenarios: where inference is billed or bring-your-own, tokens are priced with Claude Sonnet 5.5 ($2 in / $10 out / $0.10 cache-read per MTok, read on https://platform.claude.com/docs/en/about-claude/pricing); OpenAI uses gpt-6.2-sol ($2 / $10 / $0.10 cached); Mistral uses Mistral Large 4 ($0.7 / $2.1 / $0.07). Token cost for S1 = 60k in + 8k out; S2 = 500k uncached + 500k cached + 100k out; S3 = 360M in + 48M out; S4 = 20M in + 2M out. All figures CALCULATED.

## Scenario summary (USD)
| product | S1 wall-clock (active-only) | S2 | S3 | S4 |
|---|---|---|---|---|
| claude-managed-agents | 0.213 (0.203); +0.20 if 20 searches | 2.05 | 1,280 (1,216) | 1,340 (1,276) |
| openai-agents-api | 0.26 (no active-only concept); +0.20 if 20 searches | 2.05 (+$2.50/1k file-search calls, +$0.10/GB-day) | 1,560 | 1,620 |
| mistral-agents-api | 0.0588 tokens only (platform meters unpublished) | 0.595 | 352.80 + unpublished | 371.00 + unpublished (lower bound) |
| langgraph-platform | 0.212 (0.202); 0.284 if isolated with 1h scale-down | 2.05 | Dedicated 1,623.12; Serverless free-deployment 1,239 | Dedicated 2,034.12; Serverless 1,650 |
| letta-cloud | 0.243 (0.211) | 2.05 | 1,458 (1,266) | 1,718 |
| crewai-amp | 0.20 (platform $0 in Basic) | 2.05 | n/a (needs Enterprise, contact sales; tokens alone 1,200) | n/a (tokens alone 60) |

## claude-managed-agents
Pricing URL: https://platform.claude.com/docs/en/about-claude/pricing (section "Claude Managed Agents pricing").
Meters: Session runtime SKU | sandbox/harness time | "$0.08 USD per session-hour", metered on "`running` status duration", "measured to the millisecond" | VERIFIED. Tokens at model rates (Sonnet 5.5 $2/$10; Opus 5.5 $4/$20) | VERIFIED. Web search "$10 USD per 1,000 searches" | VERIFIED. Memory stores: no price found | UNVERIFIED.
Idle quote: "Time spent `idle` (waiting for your next message or a tool confirmation), `rescheduling`, or `terminated` does not count toward runtime." Also "You are not separately billed for container hours on top of session runtime." Idle NOT billed; no minimum found.
Formulas: S1 tokens 60,000×2/1M + 8,000×10/1M = 0.12+0.08 = 0.20; runtime (10/60)×0.08 = 0.0133, active (2/60)×0.08 = 0.0027. S2 0.5×2 + 0.5×0.10 + 0.1×10 = 2.05. S3 runtime 1,000×0.08 = 80 (active 16) + tokens 360×2 + 48×10 = 1,200. S4 20×2 + 2×10 = 60, + S3.
Not applicable: Batch discount ("There is no batch mode"). 1.1x for `inference_geo` us. Partner clouds: Bedrock bills separately.
UNVERIFIED: memory pricing; free credits; price history diff (CDX call failed, curl exit 7; later clerk file lists snapshots 20251209001552, 20260308001328, 20260608233204, 20260909000250).

## openai-agents-api
Pricing URLs: https://developers.openai.com/api/docs/pricing (redirect target of platform.openai.com/docs/pricing); overview page quote: "Model usage is billed at the selected model's API rates. OpenAI tools use their standard rates, and OpenAI-hosted sandboxes use standard container rates."
Meters: Containers "Hosted Shell and Code Interpreter" | sandbox | "1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92 per 20-minute session per container"; "billed by the minute, with a 5-minute minimum per session" | VERIFIED. Web search "$10.00 / 1k calls" + content tokens (preview other models $25/1k) | VERIFIED. File search storage "$0.10 / GB per day", "1 GB free" | VERIFIED. File search tool call "$2.50 / 1k calls", "applies to the Responses API only" | VERIFIED (Agents API applicability unresolved). ChatKit storage $0.10/GB-day, 1 GB free | VERIFIED. Computer use fee: none found | UNVERIFIED.
Idle: not stated whether a paused session keeps its container billed. Minimum unit: 5-minute minimum per container session, minute granularity. UNVERIFIED for idle.
Formulas: S1 container 4 GB tier (smallest ≥2 GB; assumption) 10×0.12/20 = 0.06; tokens 0.20; total 0.26. S3 60,000 min × 0.006 = 360 + 1,200 = 1,560.
UNVERIFIED: batch/flex/priority multipliers for this product, rate limits, history (CDX curl failed; clerk file lists snapshot http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/).

## mistral-agents-api
Pricing URLs: https://docs.mistral.ai/inference/pricing (mistral.ai/pricing/api redirects there), https://mistral.ai/pricing/ (Vibe/Le Chat plans).
Meters: tokens (Large 4 $0.7 in / $0.07 cached / $2.1 out per M) | VERIFIED. OCR 4.1 "$4 /1000 Pages" | VERIFIED but link to document library unconfirmed. Agent runtime, session hosting, web search, code interpreter, image generation, document library, connectors: NOT PUBLISHED on any page read | UNVERIFIED. Regional inference (+10%) | VERIFIED. Plans Pro $14.99/mo, Team $24.99/user/mo, Enterprise contact (consumer/app seats).
Idle: unknown. Session defaults (24 h or 4 h idle, from existing page) are lifecycle limits, not billing.
Overage rule quote: "If pay-as-you-go is enabled, additional usage draws from your prepaid credits. If it isn't enabled, usage can stop"; cap breach returns HTTP 402 code 2300.
Formulas: S1 0.06×0.7 + 0.008×2.1 = 0.0588 (MTok units); S2 0.5×0.7 + 0.5×0.07 + 0.1×2.1 = 0.595; S3 360×0.7 + 48×2.1 = 352.80.

## langgraph-platform
Pricing URLs: https://www.langchain.com/pricing, https://docs.langchain.com/langsmith/billing. "LSU LangChain Standard Units. $1.00 / LSU."
Meters: runtime vCPU 0.0675 LSU/vCPU-h; runtime memory 0.009 LSU/GiB-h; database vCPU 0.177; database memory 0.025 | VERIFIED. Sampled "every 5 minutes", "requested resources, not actual utilization". Serverless Small 0.072 LSU/h while running, 0 scaled-down; Dedicated Small 0.5335 LSU/h always. Seats Plus $39/seat/mo; Developer $0 (1 seat); Enterprise custom. Traces: 5k (Developer) / 10k (Plus) base traces included, "0.0025 LSU/extended trace upgrade"; base-trace overage rate tooltip not captured | UNVERIFIED. Sandboxes 0.0576 LSU/vCPU-h, 0.01845 LSU/GiB-h, 0.000123 LSU/GiB-h, per second, 8 LSU included on Plus | VERIFIED. No per-node or per-run meter now (replaced 2026-10-01); nodes assumption therefore moot.
Idle quotes: "A Dedicated deployment is charged for its minimum runtime and its database at all times." "Dedicated database charges are based on configured vCPU and memory, including while idle." "Serverless compute charges stop at scale-down, not when traffic stops." Default scale-down 1 week.
Formulas: S3 Dedicated 0.5335×720 = 384.12; Serverless 0.072×720 = 51.84 (free on Plus for the first Small deployment); tokens 1,200; seat 39. S1 serverless attributed 0.072×(10/60) = 0.012.
Price history: 2026-10-01 usage-based billing replaced per-run and uptime pricing (quote on billing page). Clerk h2 found 40 distinct digests of the pricing page since 2025-12-01 (not diffed by me).

## letta-cloud
Pricing URL: https://www.letta.com/pricing (redirects to https://docs.letta.com/pricing). 1,000 credits = $1.
Meters: sandbox runtime Regular/Large/Xlarge $0.24/$0.47/$0.70 per running hour, prorated, no free allowance, stopped storage free | VERIFIED. Server-side tool CPU $0.00015/sec | VERIFIED. Web search/fetch tools: charged but price not stated | UNVERIFIED. Letta-hosted model credit rates: not loaded (chat.letta.com/preferences/models) | UNVERIFIED. BYOK: billed by provider | VERIFIED. Plans: Free (3 agents), Pro $20/mo incl. $20 credits (20 agents), Teams Pro $20/seat/mo, Enterprise custom.
Idle quote: "Runtime is prorated by running time, with no included free runtime allowance. Stopped sandbox storage is not charged." No minimum unit found.
Formulas: S1 0.04 + 0.003 + 0.20; S3 240 + 18 + 1,200 = 1,458; active-only 48 + 18 = 66 credits-dollars + 1,200.
Assumptions: 1 s per server-side tool call; BYOK tokens; per-seat $20 credits pooling to a shared agent unconfirmed.

## crewai-amp
Pricing URL: https://www.crewai.com/pricing (redirects to crewai.com/pricing).
Meters: workflow executions: Basic "Included executions 50", "Maximum executions 50"; Enterprise "Sized to workflow", "Flexible overage" (no price) | VERIFIED. Automations: 2 (Basic). No runtime, token, seat or tool-call meter published | UNVERIFIED (absence). "Execution" undefined.
Idle: no idle meter; execution-based.
History: archive 2026-01-19 (http://web.archive.org/web/20260119213230/https://www.crewai.com/pricing): Professional "$25/month", "100 included workflow executions/month", "$0.50 per additional workflow execution", Seats 1/2/Unlimited, Enterprise "Up to 30,000" executions. All gone from the 2026-12-08 page (VERIFIED-ARCHIVE; change date not found).
Scenarios: S1 0.20; S3/S4 n/a on list prices (6,000 > 50 cap).

## METERS LIST (meter | vendor name | product)
- session runtime hour while running | "Session runtime" ($0.08/session-hour) | claude-managed-agents
- web search call | "web search" ($10 per 1,000) | claude-managed-agents, openai-agents-api
- container session, 20-minute blocks, per-minute, 5-min minimum | "Containers: Hosted Shell and Code Interpreter" | openai-agents-api
- vector store GB-day | "File search Storage" | openai-agents-api
- file-search call | "File search Tool call" ($2.50/1k) | openai-agents-api
- upload storage GB-day | "ChatKit file and image upload storage" | openai-agents-api
- pages OCR | "OCR" ($/1000 pages) | mistral-agents-api
- runtime vCPU-hour, memory GiB-hour, DB vCPU-hour, DB GiB-hour | LSU rates "Runtime vCPU / Runtime memory / Database vCPU / Database memory" | langgraph-platform
- seat-month | "seat" ($39) | langgraph-platform; "seat" ($20) | letta-cloud (Teams Pro)
- trace (base, extended upgrade) | "base traces", "extended trace upgrade" (0.0025 LSU) | langgraph-platform
- sandbox vCPU-hour / GiB-hour / GiB-hour storage | "Sandboxes" LSU rates | langgraph-platform
- sandbox running hour | "Cloud sandbox runtime" (Regular/Large/Xlarge) | letta-cloud
- server-side tool CPU second | "CPU time" ($0.00015/sec) | letta-cloud
- credits (1,000 = $1) | "credits" | letta-cloud
- stateful agents cap | "stateful agents" | letta-cloud
- workflow execution | "workflow executions" (included/maximum/overage) | crewai-amp
- automations count | "Automations" | crewai-amp

## Follow-ups
- Run the full CDX diffs (curl exit 7 on CDX in this environment) for all six pricing URLs; h1/h2 listed the snapshots (Claude 20251209/20260308/20260608/20260909; CrewAI 20260311/20260610/20260905) but did not diff content.
- Find Letta Cloud model credit rates and web-search price (chat.letta.com/preferences/models needs JS); LangSmith base-trace overage rate (tooltip).
- Find Mistral price for agent runtime and built-in tools (docs may be gated in Studio console).
- Confirm whether OpenAI container billing continues while a session waits for a function-tool result, and whether file-search call fees apply to the Agents API.
- Confirm whether Claude Managed Agents memory stores or stored transcripts carry a fee.
- Compute CrewAI "execution" definition from docs; Enterprise contact sales for price.
- Temporary download files named _tmp_s2_* remain in pricing/reports/ (not deleted; no delete tool permitted under rules).
