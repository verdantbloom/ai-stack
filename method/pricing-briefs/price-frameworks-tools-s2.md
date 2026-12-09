# Researcher brief: price-frameworks-tools-s2 (Sonnet) - L3 open-source SDKs + L4 protocols (25 short pages)

Your agent name is price-frameworks-tools-s2; your report is pricing/reports/price-frameworks-tools-s2.md.

Your pages (L3): autogen, claude-agent-sdk, crewai, dspy, genkit, google-adk, langchain, langgraph, letta, llama-stack,
microsoft-agent-framework, openai-agents-sdk, pydantic-ai, semantic-kernel, smolagents, strands-agents.
Your pages (L4): a2a, ag-ui, agent-client-protocol, agentic-commerce-protocol, function-calling, mcp,
openai-compatible-api, openapi, otel-genai.

These are SHORT pages. Use the shortest acceptable form: Checked line, a table with 1-3 rows, the six bold lines
(each may be one short line, "none" or "n/a" where true).
L3: the framework is free - state the licence (check the repo LICENSE / front matter). Then name what you actually pay:
model tokens at L7 (link the relevant L7 product page if it exists in wiki/ai-stack/products/, e.g. the vendor API
page; Glob for it), and any hosted product - but THREE hosted clouds have their own L6 pages owned by another team:
langgraph -> [[ai-stack/products/langgraph-platform|LangGraph Platform]], crewai -> [[ai-stack/products/crewai-amp|CrewAI AMP]],
letta -> [[ai-stack/products/letta-cloud|Letta Cloud]]: LINK them, do not edit or re-document them. Other useful
links: langchain -> LangSmith ([[ai-stack/products/langsmith|LangSmith]]), pydantic-ai -> Logfire (price it briefly from
pydantic.dev/pricing if loaded), genkit -> Firebase/Google Cloud billing, google-adk -> Vertex AI Agent Engine (link
an existing page if one exists), strands-agents -> Amazon Bedrock AgentCore, claude-agent-sdk -> Claude API token
billing (quote the tool fees that apply to agents: web search per 1k searches, code execution container-hours, from
docs.claude.com / platform.claude.com pricing page), openai-agents-sdk -> OpenAI tool fees (web search per 1k calls,
file search, code interpreter container) from platform.openai.com/docs/pricing. Quote these tool fees VERIFIED; they are
the hidden cost of these SDKs.
L4: Pricing section = "open specification, free (licence / governance body)". Hidden cost in one or two lines:
e.g. MCP / function-calling tool definitions consume input tokens on every request (quote a vendor doc that says tool
definitions count as input tokens, e.g. Anthropic's tool-use docs "tool use system prompt" token counts); name and
link vendors that bill per MCP/tool call (e.g. Composio [[ai-stack/products/composio|Composio]], Claude API MCP connector,
OpenAI hosted tools). agentic-commerce-protocol: check whether payment processor fees apply (Stripe / OpenAI Instant
Checkout merchant fee) and quote them if found. openai-compatible-api: a convention, free; note that "compatible"
providers bill differently (no hidden cost of its own).
Scenarios for all: n/a (free software/spec) except where a tool fee is the point (claude-agent-sdk, openai-agents-sdk:
S1 = 20 tool calls if they were web searches -> 20 x per-search fee, CALCULATED; S3 = 120,000 searches).


## Area context (from your area lead, price-frameworks-tools)
You are a researcher in the area "price-frameworks-tools" (L3 frameworks, L4 protocols, L5 tools). Read
context/taxonomy.md and context/page-format.md first (quickly). Then work through YOUR PAGES below, one at a time.

### Rules for this job
- Edit ONLY the product pages listed under "Your pages" (wiki/ai-stack/products/<slug>.md). Five other teams edit
  other pages at the same time. Do not create compare pages, the pricing hub or the glossary.
- For each page: Read it, research, then use the Edit tool to insert the "## Pricing" section (exact format from
  the shared rules: Checked line, meter table, and the six bold lines Modifiers / Free tier and credits / Tier gates /
  Limits that act like prices / Idle / hidden costs / Price history) immediately BEFORE "## Sources", and append
  your new sources as extra numbered lines at the end of "## Sources". Delete nothing.
- WRITE EACH PAGE AS SOON AS IT IS RESEARCHED. Do not batch to the end - your budget can run out.
- Quote pricing text word for word (short quotes in the table "rate" cell or in the bold lines) with URL + 2026-12-08.
- If a pricing page will not load with WebFetch: try `curl -sL -A "Mozilla/5.0" <url>` (one plain command, no pipes),
  then the docs/billing page, then the newest Wayback snapshot (`curl -s "https://archive.org/wayback/available?url=<url>"`)
  and label it VERIFIED-ARCHIVE with the snapshot date; otherwise UNVERIFIED. Never write a rate from memory.
- Every table row has an evidence label: VERIFIED, VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED.
- Rates always with the unit, e.g. `$1.00 / 1,000 requests`, `$0.000014 / vCPU-second`.
- Price history: if you have budget, run the Wayback CDX command from the shared rules for the main pricing URL and
  compare the 20251208-ish snapshot with today; otherwise write "not checked" (a clerk may fill it in later). Never invent.
- Wikilinks: [[ai-stack/products/<slug>|Name]].
- Free/open-source: state licence (from the page front matter or the repo LICENSE). Source-available licences:
  quote the commercial-use restriction - it acts like a price.

### Scenarios (model tokens are EXCLUDED - they are billed at L7; say so)
S1 = one 10-minute agent session with 20 tool calls (-> 20 searches / 20 tool calls / one 10-minute sandbox or
browser session at 1 vCPU / 2 GiB unless the product's default differs - say what you used / one trace with about
41 spans (20 tool + 21 LLM calls) / 20 vector queries / 1 workflow run with ~41 steps).
S2 = 2,000 questions, 1 retrieval query each over a 1 GB / 1M-vector (1536-dim) index (for search APIs: 2,000 searches).
S3 = 30 days x 200 sessions/day = 6,000 sessions = 1,000 session-hours, 120,000 tool calls; "running 24/7" = 720
wall-clock hours where a product bills uptime.
S4 = 10 seats + the S3 workload.
Pure frameworks/specs with no hosted offering: S1-S4 = "n/a (free software; model tokens billed at L7)".

### Deliverables
1. The Pricing section on every one of your pages.
2. pricing/reports/<your-agent-name>.md: per product: pricing URL; S1-S4 numbers with formulas and every rate
   (CALCULATED), or n/a; meters list (meter as vendor names it | function measured); fine print worth surfacing
   (idle billing, minimums, rounding, overage, tier gates, expiring credits, rate limits forcing an upgrade) WITH the
   quote and URL; UNVERIFIED items; pages you did not finish. Write the report early (after 3 pages) and extend it.
3. Final reply: the report text.
