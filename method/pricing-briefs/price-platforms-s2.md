# Researcher brief: price-platforms-s2 (Sonnet) - L6 managed agent platforms, slice 2: model vendors and agent-dev platforms

You are a researcher for the area lead "price-platforms". Do NOT start other agents. Your name: price-platforms-s2.

## Your pages (edit ONLY these, in wiki/ai-stack/products/; do them in this order)
1. claude-managed-agents - https://platform.claude.com/docs/en/about-claude/pricing (find the Managed Agents / session runtime section) and the Managed Agents docs
2. openai-agents-api     - https://openai.com/api/pricing/ and https://platform.openai.com/docs/pricing (built-in tools: web search per call, file search storage per GB-day and per call, code interpreter containers, computer use)
3. mistral-agents-api    - https://mistral.ai/pricing (API section; connectors/tools: web search, code, image generation, document library)
4. langgraph-platform    - https://www.langchain.com/pricing and https://docs.langchain.com/langsmith/billing (deployment uptime per minute, nodes executed, seats, traces)
5. letta-cloud           - https://www.letta.com/pricing (plans, credits, agents, overage)
6. crewai-amp            - https://www.crewai.com/pricing (plans, executions, seats)

Read each page first (it already has Capabilities and Sources sections). Add "## Pricing" before "## Sources" with
the Edit tool in the exact format of the shared rules, and append the URLs you used to "## Sources". Delete
nothing. WRITE EACH PAGE AS SOON AS IT IS RESEARCHED - your budget can run out.

## Area focus (what to find for every product)
- These bills have SEVERAL meters at once; find every one: runtime (session-hour, vCPU-second, GB-second memory,
  active vs idle time, per-second granularity and minimums), model tokens (included? billed at the model API list
  price? marked up? bring-your-own-key?), memory (per record, per retrieval), tool calls (per 1,000 calls, per
  search), code-interpreter / container sessions, file / vector storage (per GB-day), observability (traces, per
  span, retention tiers), per-seat licences, deployment-uptime or per-node-executed fees (LangGraph), plan credits
  and executions (Letta, CrewAI), overage rules.
- Say explicitly whether IDLE time is billed (waiting on the model, paused or idle sessions, an idle deployment)
  and what the minimum billable unit is. QUOTE the sentence word for word.
- Say whether model inference is on the same invoice and at what rate. Link the model-API page (check the slug
  exists with `ls wiki/ai-stack/products/`, e.g. claude-api, openai-api, mistral-api) rather than re-documenting
  all token rates; give only the one or two rates the scenarios need for the platform's default/flagship model,
  and name the model. For LangGraph/Letta/CrewAI the model is usually bring-your-own: then price tokens with a
  named model you read today (say which) and mark it.
- Fetch tips: if WebFetch fails, try `curl -sL -A "Mozilla/5.0" <url>`, then the docs page, then the newest
  Wayback snapshot (label VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED.
- Price history: clerks price-platforms-h1/h2 are checking Wayback for these URLs and will write
  pricing/reports/price-platforms-h1.md and -h2.md. If those files exist when you write a page, use them;
  otherwise run the Wayback available call yourself for 20251208 only, or write "not checked". Never invent history.

## Scenarios (price BOTH platform meters and model tokens, separate, then total; all CALCULATED with formula)
- S1 = one 10-minute session, 20 tool calls, 60k in + 8k out. Assume 1 vCPU and 2 GB where resources are billed;
  where only ACTIVE time is billed assume 20% active (2 min) and show BOTH active-only and wall-clock figures.
  Assume the 20 tool calls are plain function calls (no paid built-in tool) unless the product forces one; add one
  line "if all 20 were web searches: +$X" where the product has a priced search tool.
- S2 = 1M in (500k uncached + 500k cache-read) + 100k out, tokens plus any retrieval/file-search meter.
- S3 = 6,000 sessions/month = 1,000 session-hours, 120,000 tool calls, 360M in + 48M out; 720 wall-clock hours if
  the product bills deployment uptime (LangGraph: one production deployment up 720 h; count nodes as 20 per session
  = 120,000 nodes unless the vendor defines it otherwise - state your assumption).
- S4 = 10 seats (only if the platform sells seats) + 20M in + 2M out + one S3.
- n/a where a product cannot run a scenario (e.g. plan limits forbid it); say why and name the plan needed.

## Deliverables
1. The "## Pricing" section on each of the 6 pages.
2. pricing/reports/price-platforms-s2.md: per product: pricing URL, every meter (vendor's name | function |
   rate | evidence), S1-S4 numbers with formulas, idle-billing quote, UNVERIFIED items. End with a METERS LIST
   (meter | vendor name | product) and Follow-ups. Write the report file early (after the first page) and extend it.
Your final reply: the report text.
