# Report: price-frameworks-tools-s2 (checked 2026-12-08)

All 25 pages have a `## Pricing` section inserted before `## Sources`, with new sources appended as numbered lines. Nothing deleted.
Pages done: autogen, claude-agent-sdk, crewai, dspy, genkit, google-adk, langchain, langgraph, letta, llama-stack, microsoft-agent-framework, openai-agents-sdk, pydantic-ai, semantic-kernel, smolagents, strands-agents; a2a, ag-ui, agent-client-protocol, agentic-commerce-protocol, function-calling, mcp, openai-compatible-api, openapi, otel-genai.
Pages not finished: none. The generator script is pricing/reports/price-frameworks-tools-s2.gen.py (kept there because writes are limited to wiki/ and pricing/reports/).

## Licences (VERIFIED via https://api.github.com/repos/<repo>/license, 2026-12-08)
MIT: claude-agent-sdk (Python repo), crewai, dspy, langchain, langgraph, llama-stack, microsoft-agent-framework, openai-agents-sdk, pydantic-ai, semantic-kernel, ag-ui.
Apache-2.0: genkit, google-adk, letta, smolagents, strands-agents, a2a, agent-client-protocol, agentic-commerce-protocol, openapi, otel-genai (semantic-conventions repo).
autogen: API reports CC-BY-4.0 for the repo root (docs licence); the code is MIT per the page (LICENSE-CODE). mcp: API returns NOASSERTION (licence in transition, as the page already says).
No commercial-use restriction found on any of these. claude-agent-sdk: the page front matter says use is under Anthropic Commercial Terms; the Python repo is MIT.

## Meters with a price (everything else is $0 software; model tokens are billed at L7)
### claude-agent-sdk, source https://platform.claude.com/docs/en/about-claude/pricing (VERIFIED 2026-12-08)
| meter | function measured | quote |
|---|---|---|
| web search | search | "On the Claude API, web search costs $10 USD per 1,000 searches, plus standard token costs for search-generated content." "A web search that fails with an error is not billed." |
| code execution (without web search/fetch) | container time | "$0.05 USD per hour, per container"; "1,550 free hours" per org per month; "Execution time has a minimum of 5 minutes." |
| web fetch | fetch | "no additional charges" beyond tokens |
| tool-definition tokens | input tokens | "The total number of input tokens sent to the model (including in the tools parameter)"; tool-use system prompt 286 tokens (Sonnet 5.5, Opus 5.5, Haiku 5.5, auto/none), 406 (any/tool); bash +325; text editor +974 |

Fine print: "Code execution is free when used with web search or web fetch." "If files are included in the request, execution time is billed even if the tool is not called, because files are preloaded onto the container." Search results count as input tokens in later turns too. Managed Agents (separate product) adds "$0.08 USD per session-hour"; it was not put on the SDK page.

Scenarios (tool fees only, CALCULATED):
- S1 = 20 searches x $10/1,000 = $0.20.
- S3 = 120,000 x $10/1,000 = $1,200.
- S4 = $1,200 (same shared agent).
- S2 = n/a.
- Code execution instead of search: S3 = 1,000 session-hours, under the 1,550 free hours, so $0 if nothing else in the org uses it.

### openai-agents-sdk, source https://platform.openai.com/docs/pricing (VERIFIED 2026-12-08; table read from the page's embedded data)
| meter | function measured | quote |
|---|---|---|
| web search | search | "$10.00 / 1k calls" + "Search content tokens billed at model rates"; web search preview (other models) "$25.00 / 1k calls", content tokens free |
| Hosted Shell and Code Interpreter | container session | "1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92" "per 20-minute session per container" |
| file search tool call | retrieval | "$2.50 / 1k calls" |
| file search storage | stored data | "$0.10 / GB per day", "1 GB free" |

Scenarios (CALCULATED):
- S1: 20 web searches = $0.20; 20 file searches = $0.05; a 10-minute 1 GB container session (billed as one 20-minute session) = $0.03.
- S2: 2,000 file searches x $2.50/1,000 = $5.00; a 1 GB index is within the free 1 GB of storage.
- S3: 120,000 web searches = $1,200; 120,000 file searches = $300; 6,000 container sessions x $0.03 = $180.
- S4 tool fees = S3.

### pydantic-ai, via Logfire, source https://pydantic.dev/pricing (VERIFIED 2026-12-08)
Meter: telemetry records (logs, spans, metrics).
- Personal: "10M telemetry records /month (hard-capped at $0)"; "Once you hit the limit, ingestion pauses".
- Team: $49/mo, 10M included, "$2 per million additional records"; 5 seats included, "$25/extra seat".
- Growth: $249/mo, unlimited seats, up to 90-day retention.
- AI Gateway: 5% markup on built-in providers (Team), 3% (Growth); bring-your-own-key has no markup.
- Enterprise: custom (contact sales).
- Team spend cap: set by email to accounts@pydantic.dev.
- S1: n/a. The Logfire records per trace were not measured, so no calculation was done.

### agentic-commerce-protocol
Stripe's public price list: "2.9% + $0.30 per successful transaction for domestic cards" (https://stripe.com/pricing, VERIFIED 2026-12-08). This is the ordinary card rate. The extra agentic-checkout / merchant fee for OpenAI Instant Checkout was NOT found on https://docs.stripe.com/agentic-commerce or https://developers.openai.com/commerce. UNVERIFIED; the page says so.

## Hosted products linked, not documented here
[[ai-stack/products/langgraph-platform|LangGraph Platform]] (from langgraph), [[ai-stack/products/crewai-amp|CrewAI AMP]] (from crewai), [[ai-stack/products/letta-cloud|Letta Cloud]] (from letta), [[ai-stack/products/langsmith|LangSmith]] (from langchain), [[ai-stack/products/bedrock-agentcore|Bedrock AgentCore]] (from strands-agents), [[ai-stack/products/gemini-enterprise-agent-runtime|Gemini Enterprise Agent Runtime]] and [[ai-stack/products/vertex-ai|Vertex AI]] (from google-adk), [[ai-stack/products/azure-ai-foundry-agent-service|Azure AI Foundry Agent Service]] (from microsoft-agent-framework).
All other L3 pages: S1-S4 = "n/a (free software; model tokens billed at L7)".
All L4 pages: S1-S4 = n/a.

## UNVERIFIED / gaps
- genkit: Firebase / Google Cloud rates were not loaded, so that row is UNVERIFIED.
- llama-stack: provider and hardware cost is listed as UNVERIFIED.
- mcp: no MCP-connector-specific fee was found on the Claude pricing page. Composio's per-call rates were not read (composio.dev/pricing returned no pricing text in the server-rendered HTML); the mcp page only links [[ai-stack/products/composio|Composio]].
- otel-genai, openapi, a2a, ag-ui, agent-client-protocol: the hidden-cost lines are inferences, and the pages say "not measured".
- Price history: the Wayback API and CDX were unreachable from this host (curl exit 7), so every page says "Wayback not checked". A clerk can fill in claude-agent-sdk, openai-agents-sdk and pydantic-ai, the only pages with real prices.
- Wikilinks inside table cells use `[[x|y]]` with an unescaped pipe, as other pages already do (e.g. pytorch). Renderers that split on `|` may mis-split those cells; consider escaping `\|` site-wide.

## Follow-ups
- Read the Claude MCP connector docs and the OpenAI hosted-MCP tool pricing for per-call fees.
- Check autogen/semantic-kernel/microsoft-agent-framework against Azure hosting prices.
- Re-run the Wayback CDX for platform.claude.com pricing, platform.openai.com/docs/pricing and pydantic.dev/pricing when the network allows.
