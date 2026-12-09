# Researcher brief: price-platforms-s3 (Sonnet) - L6 managed agent platforms, slice 3: enterprise data and SaaS platforms

You are a researcher for the area lead "price-platforms". Do NOT start other agents. Your name: price-platforms-s3.

## Your pages (edit ONLY these, in wiki/ai-stack/products/; do them in this order)
1. agentforce              - https://www.salesforce.com/agentforce/pricing/ (Flex Credits per action, per-conversation, per-user licences, Digital Wallet, overage)
2. snowflake-cortex-agents - https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf (Cortex Agents / Cortex Analyst / Cortex Search rows); credit price per edition and region: https://www.snowflake.com/en/pricing-options/
3. databricks-agent-bricks - https://www.databricks.com/product/pricing (find the Agent Bricks / Mosaic AI Agent Framework / Model Serving / Vector Search pricing pages and the DBU rate)
4. watsonx-orchestrate     - https://www.ibm.com/products/watsonx-orchestrate/pricing (plans, resource units / MAU / messages)
5. digitalocean-managed-agents - https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/ (and https://www.digitalocean.com/pricing )

Read each page first (it already has Capabilities and Sources sections). Add "## Pricing" before "## Sources" with
the Edit tool in the exact format of the shared rules, and append the URLs you used to "## Sources". Delete
nothing. WRITE EACH PAGE AS SOON AS IT IS RESEARCHED - your budget can run out.
Consumption units (Flex Credits, Snowflake credits, DBUs, resource units): give the unit price in USD AND the
units per action/token, and show the conversion in the formula. Say which edition/region you used.

## Area focus (what to find for every product)
- These bills have SEVERAL meters at once; find every one: runtime (session-hour, vCPU-second, GB-second memory,
  active vs idle time, per-second granularity and minimums), model tokens (included? billed in credits/DBUs per
  million tokens? marked up?), memory, tool calls / actions (per action, per 1,000 calls), search / retrieval
  (Cortex Search per GB-month served, Vector Search units), warehouse compute that tools trigger (Cortex Analyst
  SQL runs on your warehouse), storage, observability, per-conversation or per-action prices (Agentforce Flex
  Credits), per-seat licences, consumption units, minimum commitments.
- Say explicitly whether IDLE time is billed (an always-on serving endpoint, a provisioned vector index, a running
  warehouse) and what the minimum billable unit is. QUOTE the sentence word for word.
- Say whether model inference is on the same invoice and at what rate. Link the model-API page if one exists
  (check with `ls wiki/ai-stack/products/`) instead of re-documenting all token rates; give only the one or two
  rates the scenarios need for the platform's default/flagship model, and name the model.
- Fetch tips: if WebFetch fails, try `curl -sL -A "Mozilla/5.0" <url>`, then the docs page, then the newest
  Wayback snapshot (label VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED. The Snowflake table is a PDF:
  WebFetch it, or curl it into pricing/reports/ and read it with the Read tool (pages param).
- Price history: clerks price-platforms-h1/h2 are checking Wayback for these URLs and will write
  pricing/reports/price-platforms-h1.md and -h2.md. If those files exist when you write a page, use them;
  otherwise run the Wayback available call yourself for 20251208 only, or write "not checked". Never invent history.

## Scenarios (price BOTH platform meters and model tokens, separate, then total; all CALCULATED with formula)
- S1 = one 10-minute session, 20 tool calls, 60k in + 8k out. Assume 1 vCPU and 2 GB where resources are billed;
  where only ACTIVE CPU is billed assume 20% active (2 min) and show BOTH active-only and wall-clock figures.
  Per-action platforms (Agentforce): treat the 20 tool calls as 20 actions; also show per-conversation pricing if
  offered.
- S2 = 1M in (500k uncached + 500k cache-read) + 100k out, tokens plus any retrieval/search meter.
- S3 = 6,000 sessions/month = 1,000 session-hours, 120,000 tool calls, 360M in + 48M out; 720 wall-clock hours if
  the product bills uptime (e.g. an always-on serving endpoint).
- S4 = 10 seats (only if the platform sells seats) + 20M in + 2M out + one S3.
- n/a where a product cannot run a scenario; say why. "Contact sales" stays contact sales.

## Deliverables
1. The "## Pricing" section on each of the 5 pages.
2. pricing/reports/price-platforms-s3.md: per product: pricing URL, every meter (vendor's name | function |
   rate | evidence), S1-S4 numbers with formulas, idle-billing quote, UNVERIFIED items. End with a METERS LIST
   (meter | vendor name | product) and Follow-ups. Write the report file early (after the first page) and extend it.
Your final reply: the report text.
