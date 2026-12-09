# price-platforms-s3: L6 enterprise data / SaaS platforms (pricing pass)

Checked 2026-12-08. Pages edited (only "## Pricing" and "## Sources"): agentforce, snowflake-cortex-agents, databricks-agent-bricks, watsonx-orchestrate, digitalocean-managed-agents. All scenario numbers CALCULATED from the rates shown; the full formulas are on each page.

## 1. Salesforce Agentforce — https://www.salesforce.com/agentforce/pricing/ (VERIFIED, curl with browser UA)
| meter (vendor name) | function | rate | evidence |
|---|---|---|---|
| Flex Credits | pool drawn by actions | $500 per 100k credits = $0.005/credit | "Flex Credits Pay per Action ... $ 500 USD/Per 100k Credits" |
| Action | one agent action | 20 credits = $0.10 | "Agentforce actions are 20 Flex Credits, while Agentforce Voice actions are 30 Flex Credits." |
| Voice action | voice-channel action | 30 credits = $0.15 | same |
| Conversations | flat per customer-facing conversation | $2 | "$ 2 USD/Per conversation" |
| Agentforce User License | employee seat | $5/user/month, requires Flex Credits | "(Requires Flex Credits)" |
| Coworker licence | per-user SKU | $50/user/month, 30 MB indexing/user/month | page |
| Add-ons / Max Edition | unmetered employee use | $150 (Industries $175, Flat Fee Access $125)/user/month; Max "from $550 user / month", 2.75M credits/org/year | page |
| Help Agent Resolutions | resolved case | $2 | page |
Scenarios: S1 20 actions = $2.00 (or 1 conversation $2.00); tokens not a meter. S2 n/a (no token meter). S3 120,000 actions × $0.10 = $12,000 (or 6,000 conversations × $2 = $12,000). S4 10 × $5 + $12,000 = $12,050 (seat usage still draws credits; tokens n/a).
Idle: no idle or runtime meter (SaaS). "There is no overage penalty. If you exceed your entitlement, your rate is your contracted rate billed monthly in arrears." "Unused Flex Credits do not roll over into subsequent subscription terms."
Model inference: not itemised; inside the action price. Cannot be compared per token.
UNVERIFIED: how a "conversation" is delimited; whether actions cap tokens; Pre-Commit discount levels; Salesforce Help "Generative AI Usage and Billing" not read.
Price history: 2025-10-31 Wayback snapshot shows the same $500 / $2 / $5 / 20 / 30 numbers; 31 digests since 2025-12-01 (h1 report) not read, so intermediate changes not ruled out.

## 2. Snowflake Cortex Agents — Service Consumption Table PDF (effective 2026-12-03)
Live URL returned 403; read the Wayback copy (VERIFIED-ARCHIVE) pages 1-6, 12-13, 17-25. Region AWS US East (N. Virginia), On Demand. Platform Credit: Standard $2 / Enterprise $3 / Business Critical $4 / VPS $6. AI Credit: Global $2.00, Regional $2.20 (Capacity from $1.96 down to $1.88).
| meter (vendor name) | function | rate | evidence |
|---|---|---|---|
| Table 6(d) "Snowflake CoWork, Cortex Agents, & Cortex Analyst via ..." AI Credits per 1M tokens | agent orchestration tokens (and Analyst via agent) | claude-sonnet-5-5 1.30 in / 6.50 out / 1.625 cache write / 0.065 cache read = $2.60 / $13.00 / $3.25 / $0.13 per 1M | PDF p.21 |
| Cortex Tools | tool calls | 0 AI credits per 1k calls to Snowflake endpoints; 8 AI credits per 1k (= $0.016/call) for third-party agents to non-Snowflake endpoints | p.24 |
| Cortex Analyst (API) | text-to-SQL message | 67 Platform Credits per 1,000 messages (= $0.134 Standard, $0.201 Enterprise per message) | p.24, fn 24: only when using the Analyst API |
| Cortex Search | retrieval index | 6.3 AI Credits per GB/mo indexed = $12.60/GB-month | p.24 |
| Batch Cortex Search | batch retrieval | 0.12 AI Credits per GB/hr | p.24 |
| Virtual warehouse | SQL from tools | XS Standard 1 credit/hr (S 2, M 4); Gen 2 XS AWS 1.35; per second, 60 s minimum per start | p.1-2 |
| Cloud Services | metadata layer | 4.4 credits/hr; free while ≤ 10% of daily warehouse credits | p.1 |
| Storage | data at rest | $23/TB/month (US East, On Demand) | p.6 |
| Data transfer | egress | $0 same region; $20/TB cross-region same cloud; $90/TB internet | p.13 |
| Dynamic Model Routing | routing | 0.10 AI Credits per 1M tokens extra | p.24 |
| Provisioned Throughput | reserved model capacity | 0.08 Platform Credits per PTU-hour AWS, 1-month term, non-refundable | p.24 |
Scenarios (Sonnet-5-5, $2.60 in / $13.00 out): S1 tokens $0.26, tools $0, optional XS warehouse 10 min $0.33 (Standard). S2 0.5 × 2.60 + 0.5 × 0.13 + 0.1 × 13 = $2.665 + Cortex Search $12.60/GB-month. S3 360 × 2.60 + 48 × 13 = $1,560 (tools $0; warehouse 720 h × $2 = $1,440 optional). S4 seats n/a; 20 × 2.60 + 2 × 13 = $78; + S3 = $1,638.
Idle quotes: "When a Virtual Warehouse or Compute Node is suspended, it does not use any Platform Credits"; "a minimum of one minute's worth of Platform Credits will be consumed" on start/resume. Cortex Search bills "6.3 AI Credits per GB/mo of indexed data" regardless of queries.
Model inference on the same invoice; agent rate is about 30% above the Cortex Complete rate for the same model (sonnet-5-5 1.30 vs 1.00 input).
UNVERIFIED: free trial credits (pricing-options page not fetched); agent object / thread / session meter (none found); orchestration budget; edition gating of agents; price history (CDX refused). Footnote 23: +100% on some Gemini models on 2027-01-01.

## 3. Databricks Agent Bricks — https://www.databricks.com/product/pricing and sub-pages
Rate tables are JS-rendered; I read each page's text from /en-pricing-assets/page-data/product/pricing/<page>/page-data.json (vendor text, VERIFIED). AWS Premium US East.
| meter (vendor name) | function | rate | evidence |
|---|---|---|---|
| Databricks Apps ("All-Purpose Serverless"/"Interactive Serverless" SKU) | agent runtime (Agent Bricks agents run as Apps) | $0.75/DBU; Medium 0.5 DBU/hr = $0.375/hr, Large 1 DBU/hr, XLarge 3 DBU/hr | "Each hour of an app will be billed against this SKU using the following rates: Medium app: 0.5 DBU/hr ..." |
| Anthropic Model Serving SKU, pay-per-token | model tokens | Sonnet 5.5: 28.571 in / 142.857 out / 1.429 cache read / 35.714 cache write DBU per 1M = $2.00 / $10.00 / $0.10 / $2.50 at $0.07/DBU (implied; $/DBU of this SKU not printed) | proprietary-foundation-model-serving page |
| Serverless Real-time Inference (CPU serving) | legacy endpoint | 4 DBU/hr = $0.28/hr | "Standard workloads will be billed at 4 DBU per hour" |
| AI Search unit | retrieval | Standard 4.0 DBU/hr ($0.28/hr, ~2M 768-dim vectors); Storage Optimized 18.286 DBU/hr | AI Search page |
| AI Search reranker | rerank | $2.00 per 1k queries ($0.07/DBU US East) | page |
| AI Search storage | index | $0.23/GB above 30 GB | page |
| Knowledge Assistant answer | KB answer | $0.075/answer (promo); closed to new customers | agent-bricks page |
| Lakebase | memory store | main page "Starting at $ 0.069 / CU"; 15 DSU per GB-month | lakebase page |
| Regional endpoint | data residency | +10% DBU on ⌖ models | page |
Scenarios: S1 runtime 10/60 × $0.375 = $0.0625 (apps bill provisioned running time, no active-only variant) + tokens $0.20 + tools $0 = $0.2625. S2 tokens $2.05 (+ AI Search unit $0.28/hr). S3 720 × $0.375 = $270 + tokens $1,200 = $1,470 (+ AI Search 720 × $0.28 = $201.60 optional). S4 seats n/a; $60 + $1,470 = $1,530.
Idle quotes: "Apps are billed per hour of compute time while running, based on provisioned capacity." Serving: "If 'scale to zero' is selected, scale to zero happens automatically after 30 minutes of no requests ... You are not charged during this time period." AI Search: "Both ... packages offer scale-to-one unit options" (no zero).
UNVERIFIED: tool-call / Unity Gateway price; Enterprise-tier $/DBU; the Anthropic SKU's own $/DBU; price history (Wayback refused; Apps page metadata modified_time "Wed, 07/08/2026"); Free Edition limits.

## 4. IBM watsonx Orchestrate — https://www.ibm.com/products/watsonx-orchestrate/pricing (VERIFIED)
| meter (vendor name) | function | rate | evidence |
|---|---|---|---|
| Essentials plan | platform | "Starting at $578.00 USD Per month" | page |
| Standard plan | platform, higher caps | "Starting at $6,930.00 USD Per month" | page |
| Premium plan | data isolation | "Contact us" (contact sales) | page |
| Monthly active users | cap | 4,000 / 40,000 / Custom | page |
| Messages per month | cap | up to 200,000 / 2,000,000 / Custom; "Message usage Capped per user" | page |
| Documents | cap | up to 10 GB | page |
| Partner add-ons | bundled allowances (API calls, credits) | prices not shown | page |
Page names no resource-unit, token, tool-call or runtime meter. Scenarios: S1 n/a (flat plan, $578/month). S2 n/a. S3 $578 if ≤ 200,000 messages (6,000 sessions → ≤ 33 messages each), else $6,930. S4 $578 – $6,930 (message volume unknown). Per-message equivalents if cap fully used: $0.00289 / $0.003465.
Idle: flat monthly fee regardless of use. Model inference: part of plan ("Core AI and LLMs", "Premier LLM"), no token rate.
UNVERIFIED: definition of a "message"; overage behaviour; AWS Marketplace price; Premium price; price history (Wayback snapshot 2025-12-09 exists, text not readable).

## 5. DigitalOcean Managed Agents — docs.digitalocean.com/.../agent-harness-runtime/details/pricing/ (VERIFIED, "Last verified 4 Dec 2026")
| meter (vendor name) | function | rate | evidence |
|---|---|---|---|
| Harness Runtime CPU | runtime | $0.044 per vCPU-hour, actual CPU consumed, per second | "When an agent is waiting and consuming no CPU, its CPU charge falls to zero." |
| Harness Runtime memory | runtime | $0.0095 per GB-hour, actual memory allocated | page |
| Session storage | state | $0.05/GiB-month | page |
| Snapshots/checkpoints; custom templates | state | $0.05/GiB-month each | "Retained checkpoints continue to accrue storage charges while a session is paused" |
| Egress | network | $0.01/GiB | page |
| Action Gateway tool invocation | tool calls | $0.10 per 1,000 | "Action Gateway charges $0.10 per 1,000 standard SaaS or MCP tool invocations." |
| Exa web search / fetch | search | $10.10 / $3.10 per 1,000 calls | action-gateway page |
| Claude Sonnet 5.5 (Serverless Inference) | tokens | $2.00 in / $10.00 out / $2.50 cache write 5m / $4.00 cache write 1h / $0.20 cache read per 1M | inference pricing page |
| Agent Droplets Pro / Team | prepaid discount | $50 (15%, covers $58.82) / $200 (20%, covers $250); third-party models not discounted | page |
Scenarios (1 vCPU + 2 GB = $0.063/hr): S1 wall-clock $0.0105 or active-only $0.00463 + tools $0.002 + tokens $0.20 = $0.2125 / $0.2066. S2 $2.10. S3 1,000 session-hours: $63.00 wall-clock or $27.80 active-only + tools $12.00 + tokens $1,200 = $1,275.00 / $1,239.80. S4 seats n/a; $60 + S3 = $1,335.00 / $1,299.80.
Idle: CPU zero while waiting, memory still billed while the session runs; "Pausing a session stops compute charges while preserving the sandbox's files and conversation history". "There is no per-session or per-product spend limit for Harness Runtime." Idle suspend 15 min default (from the page's Capabilities).
UNVERIFIED: DigitalOcean-hosted model rates (Kimi K3, GLM-5.3); price history (earliest snapshot 2026-10-12 not readable; product only in preview since 2026-09-21).

## METERS LIST (meter | vendor name | product)
- action (20 credits = $0.10) | Flex Credits / "Action" | Agentforce
- voice action (30 credits) | Agentforce Voice action | Agentforce
- conversation ($2) | Conversations | Agentforce
- seat | Agentforce User License, Coworker licence, add-ons, Max Edition | Agentforce
- resolved help case | Help Agent Resolutions | Agentforce
- model tokens (AI credits per 1M, cache write/read) | Cortex Agents table 6(d) | Snowflake Cortex Agents
- tool call (0 or 8 AI credits per 1k) | Cortex Tools | Snowflake Cortex Agents
- Analyst message (67 credits per 1k) | Cortex Analyst | Snowflake
- indexed GB-month (6.3 AI credits) | Cortex Search | Snowflake
- warehouse credit-hours, 60 s minimum | Virtual warehouse | Snowflake
- cloud services credit-hours | Cloud Services | Snowflake
- TB-month storage; TB transfer | Storage; Data Transfer | Snowflake
- PTU-hour (reservation) | Provisioned Throughput | Snowflake
- app DBU-hour | Databricks Apps (All-Purpose Serverless SKU) | Agent Bricks
- model tokens (DBU per 1M) | Anthropic Model Serving SKU | Agent Bricks
- serving endpoint DBU-hour | Serverless Real-time Inference | Agent Bricks
- vector unit DBU-hour; reranker per 1k queries; storage GB | AI Search | Agent Bricks
- answer ($0.075) | Knowledge Assistant | Agent Bricks
- CU-hour; DSU per GB-month | Lakebase | Agent Bricks
- monthly plan; MAU cap; message cap; doc GB cap | Essentials / Standard / Premium | watsonx Orchestrate
- vCPU-hour of actual CPU | Harness Runtime CPU | DigitalOcean
- GB-hour allocated | Harness Runtime memory | DigitalOcean
- GiB-month (session, snapshot, template) | Storage | DigitalOcean
- GiB egress | Public Internet Egress | DigitalOcean
- tool call per 1,000 | Action Gateway | DigitalOcean
- web search / fetch per 1,000 | Exa tools | DigitalOcean
- model tokens | Serverless Inference | DigitalOcean
- monthly plan discount | Agent Droplets | DigitalOcean

## Follow-ups
- Databricks: get the Anthropic Model Serving $/DBU, Enterprise-tier $/DBU and AI Gateway/tool-call pricing (pricing-calculator JSON); re-read Apps page revision history once Wayback is reachable.
- Snowflake: fetch /pricing-options/ for trial credits; read the docs cost page for orchestration budgets and Cortex Search serving-warehouse cost.
- watsonx: define "message"; find overage rules and AWS Marketplace listing price.
- Agentforce: read Salesforce Help "Generative AI Usage and Billing" for what a conversation is and whether token volume is capped per action; compare the 2026-03/05/10 snapshots.
- DigitalOcean: extract DigitalOcean-hosted model rates; compare 2026-10-12 snapshot with today.
- Cross-check: Snowflake Table 6(d) charges about 30% more than the Cortex Complete rate for the same Claude model; Databricks and DigitalOcean list Sonnet 5.5 at $2.00/$10.00 but cache read at $0.10 vs $0.20.
