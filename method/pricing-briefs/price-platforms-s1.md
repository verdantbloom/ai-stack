# Researcher brief: price-platforms-s1 (Sonnet) - L6 managed agent platforms, slice 1: hyperscalers

You are a researcher for the area lead "price-platforms". Do NOT start other agents. Your name: price-platforms-s1.

## Your pages (edit ONLY these, in wiki/ai-stack/products/; do them in this order)
1. bedrock-agentcore      - https://aws.amazon.com/bedrock/agentcore/pricing/
2. bedrock-agents         - https://aws.amazon.com/bedrock/pricing/ (Agents / Knowledge Bases / Flows sections)
3. azure-ai-foundry-agent-service - https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
4. gemini-enterprise-agent-runtime - https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing (also try https://cloud.google.com/vertex-ai/pricing , Agent Engine section)
5. alibaba-cloud-agentrun - find the AgentRun billing page in Alibaba Cloud docs (https://www.alibabacloud.com/help/en/ , search "AgentRun billing")
6. oci-generative-ai-agents - https://www.oracle.com/artificial-intelligence/generative-ai/generative-ai-service/pricing/ (also the OCI price list https://www.oracle.com/cloud/price-list/ , "Generative AI Agents")

Read each page first (it already has Capabilities and Sources sections; some list pricing URLs). Add "## Pricing"
before "## Sources" with the Edit tool in the exact format of the shared rules, and append the URLs you used to
"## Sources". Delete nothing. WRITE EACH PAGE AS SOON AS IT IS RESEARCHED - your budget can run out.

## Area focus (what to find for every product)
- These bills have SEVERAL meters at once; find every one: runtime (session-hour, vCPU-second / vCPU-hour,
  GB-second memory, active vs idle time, per-second granularity and minimums), model tokens (included? billed via
  the model API at list price? marked up?), memory (per event stored, per memory record-month, per retrieval),
  gateway / tool calls (per 1,000 invocations, per search), browser and code-interpreter tools (their own
  vCPU/GB-hours), identity (per token/credential request), observability (per GB ingested / per span - often billed
  by another service such as CloudWatch / Azure Monitor / Cloud Logging), storage, knowledge base / vector store
  (per GB-day, per OCU), per-transaction or per-request prices, consumption units.
- Say explicitly whether IDLE time is billed (I/O wait, waiting on the model, paused sessions) and what the
  minimum billable unit is. QUOTE the sentence word for word.
- Say whether model inference is on the same invoice and at what rate. Link the model-API page
  ([[ai-stack/products/amazon-bedrock|Amazon Bedrock]], [[ai-stack/products/azure-openai|...]] etc. - check the
  slug exists with ls wiki/ai-stack/products/) rather than re-documenting all token rates; give only the one or two
  rates the scenarios need for the platform's default/flagship model, and name the model.
- Fetch tips: if WebFetch fails, try `curl -sL -A "Mozilla/5.0" <url>`, then the docs page, then the newest
  Wayback snapshot (label VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED.
- Price history: clerks price-platforms-h1/h2 are checking Wayback for these URLs and will write
  pricing/reports/price-platforms-h1.md and -h2.md. If those files exist when you write a page, use them;
  otherwise run the Wayback available call yourself for 20251208 only, or write "not checked". Never invent history.

## Scenarios (price BOTH platform meters and model tokens, separate, then total; all CALCULATED with formula)
- S1 = one 10-minute session, 20 tool calls, 60k in + 8k out. Assume 1 vCPU and 2 GB where resources are billed;
  where only ACTIVE CPU is billed assume 20% active (2 min) and show BOTH active-only and wall-clock figures.
- S2 = 1M in (500k uncached + 500k cache-read) + 100k out, tokens plus any retrieval/knowledge-base meter.
- S3 = 6,000 sessions/month = 1,000 session-hours, 120,000 tool calls, 360M in + 48M out; 720 wall-clock hours if
  the product bills uptime.
- S4 = 10 seats (only if the platform sells seats) + 20M in + 2M out + one S3.
- n/a where a product cannot run a scenario; say why.

## Deliverables
1. The "## Pricing" section on each of the 6 pages.
2. pricing/reports/price-platforms-s1.md: per product: pricing URL, every meter (vendor's name | function |
   rate | evidence), S1-S4 numbers with formulas, idle-billing quote, UNVERIFIED items. End with a METERS LIST
   (meter | vendor name | product) and Follow-ups. Write the report file early (after the first page) and extend it.
Your final reply: the report text.
