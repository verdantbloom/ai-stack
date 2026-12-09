# Report: area-protocols-tools-s4

## Pages written (wiki/ai-stack/products/)
langfuse, langsmith, arize-phoenix, braintrust, zep, composio, brave-search-api, promptfoo (all 8, L5, supporting-service).

## Key findings
- Langfuse: ClickHouse acquired it (announced 2026-01-16); LICENSE copyright "ClickHouse, Inc."; MIT with ee/ directories under ee/LICENSE; Cloud Hobby 50k units free.
- Arize Phoenix: Elastic License 2.0 (source-available, not OSI open source); built-in remote MCP; converts OTel GenAI to OpenInference since 15.10.0.
- LangSmith: SDK MIT, platform proprietary; self-host is Enterprise add-on; standalone MCP server deprecated for Remote MCP.
- Zep: Community Edition deprecated; Graphiti Apache-2.0; `getzep/zep` repo is now examples only.
- Composio: Hobby 100k tool calls/mo (first-party pricing.md); SDK MIT.
- Brave: $5 monthly credit model, not an unmetered free tier; official MCP server MIT.
- promptfoo: OpenAI acquisition announced 2026-03-09; README says MIT and "now part of OpenAI".

## Sources that failed or were weak
- help.getzep.com/ce-deprecation-notice: JS-rendered; used search summary (SECONDARY).
- Brave pricing doc page: JS-rendered; only meta description and fragments read. Per-request prices and rate limits come from an activepieces.com summary (SECONDARY).
- Braintrust docs (deployment, OTel, MCP) read only through search results; pricing parsed from HTML (partial).
- langfuse.com/blog/joining-clickhouse and techcrunch promptfoo article found via search, not fetched.
- LangSmith eval/prompt docs not read.

## Gaps
- Braintrust free-tier limits; Arize AX pricing; LangSmith OTel GenAI mapping; Composio "Tool Router" (term not found in docs index); Zep free tier credits and Cloud pricing; promptfoo pricing, OTel, closing announcement; OpenInference licence; Langfuse self-host `ee/` feature gating.
- Page word counts were not checked mechanically; some may be near the 350-700 limit edges.

## Follow-ups
- Verify Brave and Zep pricing in a rendered browser.
- Add a compare page "tracing-and-eval-backends" (Langfuse, LangSmith, Phoenix, Braintrust, promptfoo).
- Check whether promptfoo's acquisition closed and whether Phoenix/Braintrust changed ownership.
- Write mem0, tavily, exa, firecrawl pages (linked but owned elsewhere).
