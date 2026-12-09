# price-platforms report - pricing pass, L6 managed agent platforms (2026-12-08)

All 17 pages have a "## Pricing" section. wiki/ai-stack/compare/pricing-l6.md is written with a meters table for
17 products, a scenario table for S1-S4, Workings, 17 fine-print items and links. I checked every page with python3
against pricing/wiki-before-pricing.tgz: each has "## Pricing" before "## Sources", "Checked 2026-12-08", all six
bold lines, and every page grew. No original line was lost. Two source lines were rewritten in place with more
detail (claude-managed-agents and snowflake-cortex-agents).

## Coverage
| product | has Pricing section | evidence quality | pricing URL |
|---|---|---|---|
| agentforce | yes | VERIFIED (re-checked by lead: $500/100k credits, 20 credits/action, $2/conversation, rollover + overage quotes) | https://www.salesforce.com/agentforce/pricing/ |
| alibaba-cloud-agentrun | yes | partial: sandbox VERIFIED; AgentRun runtime and tokens UNVERIFIED (no English billing page) | https://www.alibabacloud.com/help/en/functioncompute/pay-as-you-go-of-fc-agent-sandbox |
| azure-ai-foundry-agent-service | yes | VERIFIED (lead re-checked $0.0994/vCPU-h us-east from data-amount JSON); model rate on Foundry UNVERIFIED | https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ |
| bedrock-agentcore | yes | VERIFIED (lead re-read the full rate table and idle/minimum quotes) | https://aws.amazon.com/bedrock/agentcore/pricing/ |
| bedrock-agents | yes | VERIFIED (lead re-checked the "no charge" FAQ quote); some KB rates script-loaded, UNVERIFIED | https://aws.amazon.com/bedrock/pricing/ |
| claude-managed-agents | yes | VERIFIED (lead re-checked $0.08/session-hour, idle rule, Sonnet 5.5 $2/$10/$0.10) | https://platform.claude.com/docs/en/about-claude/pricing |
| crewai-amp | yes | VERIFIED (plan caps); Enterprise = contact sales | https://www.crewai.com/pricing |
| databricks-agent-bricks | yes | VERIFIED (page-data.json text); $/DBU of the Anthropic SKU implied | https://www.databricks.com/product/pricing |
| digitalocean-managed-agents | yes | VERIFIED (lead re-checked $0.044/vCPU-h, checkpoint and spend-limit quotes) | https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ |
| gemini-enterprise-agent-runtime | yes | VERIFIED (lead re-checked $0.085/vCPU-h, $0.009/GiB-h, idle quote); model rate on Google UNVERIFIED | https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing |
| langgraph-platform | yes | VERIFIED (lead re-checked 0.5335 / 0.072 LSU and the "at all times" quote) | https://docs.langchain.com/langsmith/billing , https://www.langchain.com/pricing |
| letta-cloud | yes | VERIFIED (sandbox, tool CPU); hosted-model credit rates and web search fee UNVERIFIED | https://www.letta.com/pricing |
| mistral-agents-api | yes | tokens VERIFIED; agent runtime and built-in tools not published (UNVERIFIED) | https://docs.mistral.ai/inference/pricing |
| oci-generative-ai-agents | yes | rate VERIFIED (lead re-read price API B110461: USD 0.003 per 10,000 transactions); "transaction = character" SECONDARY; model rates UNVERIFIED | https://www.oracle.com/cloud/price-list/ |
| openai-agents-api | yes | VERIFIED (lead re-checked container tiers, 5-minute minimum, gpt-6.2-sol $2/$10/$0.10) | https://developers.openai.com/api/docs/pricing |
| snowflake-cortex-agents | yes | VERIFIED-ARCHIVE (live PDF returned 403; Wayback copy effective 2026-12-03) | https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf |
| watsonx-orchestrate | yes | VERIFIED (plans and caps); Premium = contact sales; "message" undefined | https://www.ibm.com/products/watsonx-orchestrate/pricing |

## METERS LIST (for the glossary): meter | vendor's name | products
- vCPU-hour of runtime, active CPU only (idle I/O free) | "Runtime microVMs v2 CPU" / "Harness Runtime CPU" | bedrock-agentcore, digitalocean-managed-agents
- vCPU-hour of runtime, allocated | "Hosted agents vCPU (hour)" / "Agent Compute" / LSU "Runtime vCPU" | azure-ai-foundry-agent-service, gemini-enterprise-agent-runtime, langgraph-platform
- GB-hour of memory (peak or allocated) | "Runtime v2 Memory" / "Memory (GiB-hour)" / "Agent Memory" / "Harness Runtime memory" / LSU "Runtime memory" | bedrock-agentcore, azure-ai-foundry-agent-service, gemini-enterprise-agent-runtime, digitalocean-managed-agents, langgraph-platform
- session-hour while running | "Session runtime" | claude-managed-agents
- sandbox running-hour by size | "Cloud sandbox runtime" | letta-cloud
- container session (20-min blocks, per-minute, 5-min minimum) | "Containers: Hosted Shell and Code Interpreter" | openai-agents-api
- sandbox session | "Code Interpreter" per session | azure-ai-foundry-agent-service
- browser / code sandbox vCPU-hour + GB-hour | "Browser Tool", "Code Interpreter" | bedrock-agentcore
- sandbox vCPU/GiB-hour by state (active, hibernation) | "FC Agent Sandbox" | alibaba-cloud-agentrun
- deployment uptime (always billed) | "Dedicated" deployment minimum (runtime + database) | langgraph-platform
- app uptime in DBU-hours | "Databricks Apps" (Serverless SKU) | databricks-agent-bricks
- tool invocation per 1,000 | "Gateway API Invocations" / "Action Gateway" / "Cortex Tools" / Agent Gateway (as vCPU-h) | bedrock-agentcore, digitalocean-managed-agents, snowflake-cortex-agents, gemini-enterprise-agent-runtime
- server-side tool CPU-second | "CPU time" | letta-cloud
- web search per 1,000 | "Web Search on AgentCore", "web search", "Web Search / Custom Search", Exa tools | bedrock-agentcore, claude-managed-agents, openai-agents-api, azure-ai-foundry-agent-service, digitalocean-managed-agents
- grounded answer per 1,000 calls | "Web Answer" | bedrock-agentcore
- credential request per 1,000 | "Identity" token or API key requests | bedrock-agentcore
- memory event GB (12 KB min / 64 KB max per event) and memory record | "Short-Term / Long-Term Memory" | bedrock-agentcore
- memory/session read and write ops as vCPU-h | "Memory Bank", "Sessions" | gemini-enterprise-agent-runtime
- vector / file storage per GB-day or GB-month | "File search Storage", "File Search Storage", "Cortex Search" (indexed GB-month), "Knowledge Base Storage" (GB-hour), Managed KB (GB-month), AI Search storage | openai-agents-api, azure-ai-foundry-agent-service, snowflake-cortex-agents, oci-generative-ai-agents, bedrock-agents, databricks-agent-bricks
- retrieval call per 1,000 | "File search Tool call", Managed KB "Retrieve" / "Agentic Retrieve" | openai-agents-api, bedrock-agents
- vector index unit-hour | "AI Search unit" | databricks-agent-bricks
- character-based transaction per 10,000 | "OCI Generative AI Agents", "Data Ingestion" | oci-generative-ai-agents
- model tokens repriced in credits/DBUs | AI Credits per 1M (Table 6(d)); Anthropic Model Serving DBU per 1M | snowflake-cortex-agents, databricks-agent-bricks
- per-action credits | "Flex Credits" (20 per action, 30 per voice action) | agentforce
- per conversation / per resolution | "Conversations", "Help Agent Resolutions" | agentforce
- per-seat licence | Agentforce User License, Plus seat, Teams Pro seat | agentforce, langgraph-platform, letta-cloud
- flat plan with MAU and message caps | Essentials / Standard | watsonx-orchestrate
- workflow executions (included / maximum) | "workflow executions" | crewai-amp
- traces (base, extended) | "base traces", "extended trace upgrade" | langgraph-platform
- flow node transitions | Flows | bedrock-agents
- warehouse credit-hours, 60 s minimum | Virtual warehouse | snowflake-cortex-agents
- committed baseline (discounted vCPU/GB-hour) | "committed baseline" | bedrock-agentcore
- EC2 instance management fee | "Runtime instances" | bedrock-agentcore

## Errors and gaps fixed in review (by the lead)
1. bedrock-agentcore price history said "not checked". I read Wayback 2025-11-29, 2026-06-14 and 2026-09-09: Runtime was $0.0895/vCPU-h and $0.00945/GB-h. It is now "v2" at $0.1276 / $0.0169 (arm) and $0.1505 / $0.0199 (x86), plus a committed-baseline tier. That is +43% CPU and +79% memory on arm. The change happened between 2026-09-09 and 2026-12-08. I wrote it on the page as a table.
2. claude-managed-agents price history said "no change claimed". I read the 2026-06-08 and 2026-09-09 snapshots: the runtime rate is unchanged, but the partner-cloud rule changed ("Not available on partner-operated cloud platforms" -> "except Amazon Bedrock. There, AWS bills sessions"). Written on the page.
3. azure-ai-foundry-agent-service price history said "not checked". I read the 2026-01-17 snapshot: only File Search ($0.11/GB-day) and Code Interpreter ($0.033/session) were priced then, and both are unchanged. The hosted-agent, Copilot-harness and Web/Custom Search meters were added later. Written on the page.
4. langgraph-platform, letta-cloud and watsonx-orchestrate: merged the clerk h2 Wayback findings into the Price history lines. LangGraph base traces went from $0.50 to $2.50 per 1k, and per-run/per-minute pricing became LSU. Letta's Pro plan went from 20,000 credits to $20 API credits, and the Max/Max Lite plans plus the tool-CPU meter were added. watsonx: the published prices are seen in the 2026-12-06 snapshot only.
5. The Gemini "active-CPU-only" S1/S3 figure in the s1 report treats all in-turn waiting as free, which is too optimistic: only "idle time spent waiting for the next prompt between turns" is free. The compare page shows only the wall-clock figure (the product page has no such figure).
6. OCI scenario totals in the s1 report had the Agents character meter standing in for model tokens. The compare page shows them as lower bounds ("n/a (≥ ...)") because the OCI model inference rates were not read.
7. Researchers labelled the Claude Sonnet 5.5 rate SECONDARY. I read it on the Anthropic page today ("$2 / MTok", "$10 / MTok", "$0.10 / MTok" cache read), so the compare page cites it as VERIFIED. Where it stands in for Bedrock, Foundry or Google model rates, those platform rates stay UNVERIFIED.
8. All scenario numbers on the compare page were recomputed with python3. All researcher arithmetic matched; no numeric error was found.

## UNVERIFIED items
- Model token rates on Bedrock, Azure Foundry and Google for the scenarios' reference model (the Anthropic list rate is used and labelled).
- Alibaba AgentRun runtime billing. OCI model inference rates and the transaction-to-character definition (SECONDARY).
- Mistral agent runtime and built-in tool prices (not published). Letta hosted-model credit rates and web-search fee. CrewAI and watsonx overage. Agentforce "conversation" definition.
- OpenAI: whether a container stays billed while waiting on a function-tool result, and whether file-search call fees apply to the Agents API.
- Databricks: $/DBU of the Anthropic Model Serving SKU (implied $0.07). Snowflake: trial credits; the live PDF returned 403 (archive copy used).
- Price history not diffed for: bedrock-agents, gemini, alibaba, oci, openai, mistral, snowflake, databricks, digitalocean (product only since 2026-09), crewai (a 2026-01-19 archive vs today's plan difference is documented; date of change not pinned), agentforce. In the morning the Wayback host refused the clerks (curl exit 7). It worked for me later.

## Agents and cost
| agent | model | cap | cost | result |
|---|---|---|---|---|
| price-platforms-s1 (AgentCore, Bedrock Agents, Azure, Gemini, AgentRun, OCI) | sonnet | $3.5 | $1.47 | 6 pages done |
| price-platforms-s2 (Claude MA, OpenAI, Mistral, LangGraph, Letta, CrewAI) | sonnet | $3.5 | $1.18 | 6 pages done |
| price-platforms-s3 (Agentforce, Snowflake, Databricks, watsonx, DigitalOcean) | sonnet | $3.5 | $1.72 | 5 pages done |
| price-platforms-h1 (Wayback, 9 URLs) | haiku | $0.8 | $0.03 | snapshot lists; no diffs (Wayback refused) |
| price-platforms-h2 (Wayback, 10 URLs) | haiku | $0.8 | $0.18 | diffs for LangGraph, Letta, watsonx, CrewAI snapshots |
| lead (me) | opus | $8 | about $3.7 | review, history, compare page, report |
Agents total about $4.58. Area total about $8.3.

## Follow-ups
- Diff the remaining Wayback snapshots now that the host answers (list in price-platforms-h1.md / -h2.md). The most important ones: the exact date of the AgentCore v2 re-price, and when the Azure hosted-agent meter was added.
- Read the Bedrock, Azure and Google per-token rates for Claude Sonnet 5.5 (AWS Price List API, Azure retail prices API) and replace the reference-rate stand-in.
- Pin the Mistral agent-tool prices (Studio console docs) and the OCI transaction definition (OCI docs pay-on-demand page).
- Scratch files left in pricing/reports/ (no delete permission): _tmp_unused.txt (lead, empty), _platforms_grab.py (lead's fetch helper), _tmp_s2_* (researcher s2 downloads). Safe to delete.
