# price-platforms-s1 report (2026-12-08)
Model rate used for all token math (SECONDARY, wiki claude-models/claude-managed-agents pages; Bedrock/Azure/etc. page rates not readable): Claude Sonnet 5.5 $2 in / $10 out / $0.10 cache-read per 1M. Bedrock's own pricing page renders rates by script, so Bedrock = UNVERIFIED, assumed equal to Anthropic list.
Token math (CALCULATED): S1 60k*2/1M + 8k*10/1M = 0.12+0.08 = $0.20. S2 500k*2/1M + 500k*0.10/1M + 100k*10/1M = 1.00+0.05+1.00 = $2.05. S3 360M*2/1M + 48M*10/1M = 720+480 = $1,200. S4 tokens 20M*2/1M + 2M*10/1M = 40+20 = $60.

## 1. bedrock-agentcore
URL: https://aws.amazon.com/bedrock/agentcore/pricing/ (VERIFIED 2026-12-08, via curl of HTML)
Meters: see page table (Runtime v2 vCPU-h/GB-h, Browser, Code Interpreter, Web Search, Web Answer, Gateway invoke/search/index, Identity, Memory ST/LT, Observability->CloudWatch, Evaluations, Policy, Agent Registry, Payments).
Idle quote: "CPU scales to zero during I/O wait (waiting for LLM responses, tool / API calls, or database queries)"; "Billing is calculated per second, using actual CPU and memory consumption, with a 1-second minimum"; "Idle memory is reclaimed automatically in Runtime v2 after 120 seconds".
Assumed: arm consumption, 1 vCPU, 2 GB. Rates: CPU $0.1276/vCPU-h, mem $0.0169/GB-h, gateway $0.005/1,000.
- S1 platform, wall-clock: 600 s = 1/6 h. CPU 0.1276/6 = 0.02127; mem 2*0.0169/6 = 0.00563; gateway 20*0.005/1000 = 0.0001 -> $0.0270. Active-only CPU (20% = 120 s) + full-session memory: CPU 0.1276*(120/3600)=0.00425; mem 0.00563; gw 0.0001 -> $0.0100. Tokens $0.20. Total $0.227 (wall) / $0.210 (active CPU).
- S2 platform: n/a (no runtime or retrieval meter used; a managed KB would be billed on the Bedrock page). Total = tokens $2.05.
- S3 platform wall: 1,000 h*(0.1276 + 2*0.0169) = 127.60+33.80 = 161.40; gateway 120,000*0.005/1000 = 0.60 -> $162.00. Active (20% CPU): 25.52+33.80+0.60 = $59.92. Tokens $1,200. Total $1,362.00 (wall) / $1,259.92 (active). (720 h uptime not billed: no idle-instance meter on consumption pricing.)
- S4: no seats. $60 tokens + S3 -> $1,422.00 / $1,319.92.
UNVERIFIED: Wayback diff (archive not reachable from host), Runtime-instances full table, service quotas, Bedrock Sonnet 5.5 rate.

## 2. bedrock-agents (Classic; closed to new customers 2026-07-30)
URL: https://aws.amazon.com/bedrock/pricing/ + FAQ https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.md
Quote: "There is no charge for Bedrock Agents Classic itself. You continue to pay only for the underlying model inference and any associated resources (Knowledge Bases, Lambda invocations, etc.) as before."
Meters: model tokens; Managed KB $5.00/GB-month storage, $1.00/1,000 Retrieve calls, $4.00/1,000 Agentic Retrieve (+$1.00/1,000 underlying); Flows $0.035/1,000 node transitions (from example); self-managed KB/rerank rates script-loaded (UNVERIFIED).
- S1: platform $0; tokens $0.20 (Classic's internal prompts add unmeasured tokens) -> $0.20. S2: tokens $2.05 + managed-KB retrieval $1.00 per 1,000 calls (calls count not specified; e.g. 100 retrievals = $0.10; storage $5/GB-mo). S3: runtime n/a (no hosting meter); tokens $1,200 (+120,000 tool calls: Lambda at AWS rates, not priced). S4: $60 + $1,200 = $1,260. Idle: nothing hosted, nothing billed except KB storage.

## 3. azure-ai-foundry-agent-service
URL: https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ (rates read from embedded data-amount JSON; text shows "$-"). Docs quotes in page.
Meters: hosted agents $0.0994/vCPU-h, $0.0118/GiB-h (us-east); Copilot harness same (us-east-2, preview); Code Interpreter $0.033/session; File Search $0.11/GB-day (1 GB free); Web/Custom Search $14/1,000; prompt agents no charge; tokens via Foundry Models (rate UNVERIFIED).
Idle: "Billing is based on the CPU and memory allocated to each active session, not what your code uses"; idle timeout 2-240 min (default 15) before deprovision.
- S1 (1 vCPU, 2 GiB, allocation-based so wall-clock only): 0.0994/6 + 2*0.0118/6 = 0.016567+0.003933 = $0.0205; tokens $0.20 -> $0.2205 (add $0.033 if Code Interpreter used). No active-only figure (allocated resources billed while compute runs).
- S2: prompt agent no charge; tokens $2.05; File Search storage $0.11/GB-day above 1 GB.
- S3: 1,000 h * (0.0994 + 2*0.0118) = 99.40+23.60 = $123.00; tokens $1,200 -> $1,323.00. (Optional Code Interpreter 6,000*0.033 = $198.)
- S4: $60 + $1,323.00 = $1,383.00.

## 4. gemini-enterprise-agent-runtime
URL: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
Meters: Agent Compute $0.085/vCPU-h; Agent Memory $0.009/GiB-h; Agent Storage $0.30/GiB-month; Gateway 15,000 calls = 1 vCPU-h; Memory Bank/Sessions reads 3M per vCPU-h, writes 1M per vCPU-h; evaluations 15,000 per vCPU-h; tokens at model SKU.
Idle quote: "All usage is rounded to the nearest second. For Runtime, idle time spent waiting for the next prompt between turns is not billed."
- S1 wall: 0.085/6 + 2*0.009/6 = 0.014167+0.003 = 0.017167; gateway 20/15,000*0.085 = 0.000113 -> $0.0173. Active-CPU-only (20%): 0.002833+0.003 (memory full) +0.000113 = $0.0059 (note: only between-turn idle is exempt; this is an optimistic bound). Tokens $0.20 (Gemini/Sonnet rate UNVERIFIED on Google) -> $0.217.
- S2: tokens $2.05; no retrieval meter read (Vertex RAG/Search not on this page).
- S3 wall: 1,000*(0.085+0.018) = $103.00; gateway 120,000/15,000*0.085 = $0.68 -> $103.68; tokens $1,200 -> $1,303.68. Optimistic (20% CPU): 17.00+18.00+0.68 = $35.68 -> $1,235.68.
- S4: $60 + $1,303.68 = $1,363.68.

## 5. alibaba-cloud-agentrun
No AgentRun billing page found. Only FC Agent Sandbox page (https://www.alibabacloud.com/help/en/functioncompute/pay-as-you-go-of-fc-agent-sandbox, VERIFIED): Std USD 0.01224/vCPU-h, 0.006012/GiB-h, disk 0.00031896/GiB-h (0.00025308 outside mainland), 15 GiB free; per-second, 1 s minimum; deep hibernation bills disk only.
- S1 sandbox only (Std, 1 vCPU, 2 GiB, active the whole 10 min): (0.01224 + 2*0.006012)/6 = 0.024264/6 = $0.00404. Runtime (FC) and tokens UNVERIFIED -> total n/a. S2: n/a. S3 sandbox only: 1,000*0.024264 = $24.26 (invite-only preview per search summary). S4: n/a (seat and runtime meters unknown).

## 6. oci-generative-ai-agents
URL: https://www.oracle.com/cloud/price-list/ + price API (partNumber B110461-3, lastUpdated 2026-12-03).
Meters: Agents USD 0.003 per 10,000 transactions (transaction = character, SECONDARY); KB storage USD 0.0084/GB-hour; Data ingestion USD 0.0003 per 10,000 transactions.
Assumption (CALCULATED, flagged): 1 token = 4 characters, every token counts as a transaction; Sonnet not available on OCI so token $ is n/a and the Agents meter replaces it.
- S1: 68,000 tokens*4 = 272,000 chars = 27.2 units * 0.003 = $0.0816. S2: 1.1M*4 = 4.4M chars = 440 units * 0.003 = $1.32 (+KB storage $0.0084/GB-h). S3: 408M*4 = 1.632B chars = 163,200 units * 0.003 = $489.60. S4: 22M*4 = 88M = 8,800 units*0.003 = $26.40 + $489.60 = $516.00. No idle/runtime meter.

UNVERIFIED overall: Wayback history for all six; Bedrock/Azure/Google model rates for Sonnet 5.5; AgentRun runtime rates; OCI transaction-to-turn mapping; quotas.

## METERS LIST (meter | vendor name | product)
- runtime CPU | "Runtime v2 CPU" per vCPU-hour | bedrock-agentcore
- runtime memory | "Runtime v2 Memory" per GB-hour | bedrock-agentcore
- runtime compute (EC2) | "Runtime instances" + 12% fee | bedrock-agentcore
- browser vCPU/GB-h | "Browser Tool" | bedrock-agentcore
- code sandbox vCPU/GB-h | "Code Interpreter" | bedrock-agentcore
- search queries | "Web Search on AgentCore" | bedrock-agentcore
- answer calls | "Web Answer" per 1,000 tool calls | bedrock-agentcore
- tool invocations / search / indexing | Gateway API Invocations, Search API, Tool Indexing | bedrock-agentcore
- credential requests | Identity token or API key requests | bedrock-agentcore
- short-term memory GB | Short-Term Memory Ingestion/Retrieval/Storage | bedrock-agentcore
- long-term memory records | Long-Term Memory Storage/Retrieval | bedrock-agentcore
- spans/logs | Observability (CloudWatch) | bedrock-agentcore
- evaluation tasks + judge tokens | Evaluations | bedrock-agentcore
- authorization requests + policy tokens | Policy | bedrock-agentcore
- registry records/calls | AWS Agent Registry | bedrock-agentcore
- wallet operations | Payments | bedrock-agentcore
- orchestration | none (no charge) | bedrock-agents
- KB GB-month / retrieve calls / agentic calls | Managed KB Index Storage, Standard Retrieval, Agentic Retrieval | bedrock-agents
- flow node transitions | Flows | bedrock-agents
- hosted vCPU-h / GiB-h | Hosted agents | azure-ai-foundry-agent-service
- harness vCPU-h / GiB-h | Microsoft Copilot harness | azure-ai-foundry-agent-service
- code sessions | Code Interpreter per session | azure-ai-foundry-agent-service
- vector GB-day | File Search Storage | azure-ai-foundry-agent-service
- search transactions | Web Search / Custom Search | azure-ai-foundry-agent-service
- vCPU-h | Agent Compute | gemini-enterprise-agent-runtime
- GiB-h | Agent Memory (RAM) | gemini-enterprise-agent-runtime
- GiB-month | Agent Storage | gemini-enterprise-agent-runtime
- gateway calls (as vCPU-h fraction) | Agent Gateway | gemini-enterprise-agent-runtime
- memory/session read+write ops (as vCPU-h fraction) | Memory Bank, Sessions, Skill Registry | gemini-enterprise-agent-runtime
- evaluations (as vCPU-h fraction) | Evaluation | gemini-enterprise-agent-runtime
- sandbox vCPU-h / GiB-h / disk GiB-h by state | Eco/Std/Pro Active, Light/Deep Hibernation | alibaba-cloud-agentrun
- snapshot / template pre-warm GiB-h | Snapshot fee, Template pre-warming | alibaba-cloud-agentrun
- characters | "Generative AI Agents" per 10,000 transactions | oci-generative-ai-agents
- KB GB-hour | Knowledge Base Storage | oci-generative-ai-agents
- ingestion characters | Data Ingestion per 10,000 transactions | oci-generative-ai-agents

## Follow-ups
- Wayback history for all six URLs (archive.org not reachable from this host; retry from another).
- Read Bedrock model rates (page is script-rendered; use AWS Price List API) and Azure/Google Claude rates.
- Find AgentRun runtime billing (Chinese-language docs or console) and the OCI "transaction" definition on the Agents docs.
- Read AgentCore "Runtime instances" table and Flexible Savings Plan terms on Google's page.
