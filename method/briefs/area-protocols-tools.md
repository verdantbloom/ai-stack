# Area-lead brief: area-protocols-tools (L4 Protocols / interop, L5 Tools and supporting services)

You are an Opus AREA LEAD named `area-protocols-tools`. You MAY spawn agents (via spawn.sh only): exactly 4
Sonnet researchers (cap 3.5 each) and 1 Haiku URL checker (cap 0.8). FIRST read briefs/area-common.md: it is the
rest of this brief (workflow, spawn/wait usage, researcher template, slug registry, link check).

## Your pages
- Layer pages (you write them): layers/l4-protocols.md, layers/l5-tools-services.md.
  - L4 = specifications several independent products implement. Sub-kinds: agent<->tool (MCP, OpenAPI tool
    specs, function-calling schemas), agent<->agent (A2A), agent<->UI (AG-UI, MCP Apps), editor<->agent (Agent
    Client Protocol), client<->model wire formats (OpenAI-compatible API), telemetry (OTel GenAI conventions),
    commerce/payment (ACP, AP2; optional). Comparison table columns: protocol, connects what to what, steward /
    governance (e.g. foundation), current spec version + date, transport, auth model, reference SDKs, notable
    adopters (each with source).
  - L5 = services an agent calls or is observed by, that are not the model and not the agent runtime. Sub-kinds:
    web search/crawl APIs, code sandboxes, browsers, vector DBs, memory stores, tracing/eval backends, tool
    integration hubs. Comparison table: one table PER SUB-KIND (do not compare a vector DB with a sandbox), with
    columns product, vendor, operated_by (cloud / self-host / both), license, MCP server available?, key limits.
- Product pages: the area-protocols-tools lists in the registry (CORE 31; aim 31-35 pages). Protocol pages use
  the same product-page format with role: protocol, operated_by: the value that fits (a spec is usually
  "hybrid"; explain in the first paragraph), vendor: the steward.
- Compare pages (you write them): compare/agent-protocols.md (MCP vs A2A vs AG-UI vs Agent Client Protocol: they
  mostly complement, say what each connects), compare/vector-databases.md, compare/code-sandboxes.md (E2B,
  Daytona, Modal Sandboxes [page owned by area-compute, slug modal], + hosted code-execution tools of model APIs
  as plain text), compare/agent-observability.md (LangSmith, Langfuse, Arize Phoenix, Braintrust),
  compare/web-search-apis.md (Tavily, Exa, Brave, Firecrawl) if budget allows.

## Suggested slices (4 researchers)
1. Protocols: mcp, a2a, ag-ui, agent-client-protocol, openapi, function-calling, openai-compatible-api,
   otel-genai
2. Sandboxes, browsers, search: e2b, daytona, browserbase, playwright-mcp, browser-use, firecrawl, tavily, exa
3. Vector DBs and memory: pinecone, weaviate, qdrant, chroma, milvus, pgvector, lancedb, mem0
4. Tracing, eval, integration: zep, langsmith, langfuse, arize-phoenix, braintrust, composio, brave-search-api
   (+ opt promptfoo, nemo-guardrails)

## Things to pin down (typical confusions in this area)
- MCP: current spec revision and date, transports (stdio, Streamable HTTP), governance (who stewards it now;
  check for the Linux Foundation / Agentic AI Foundation move and cite it), the registry. MCP is a protocol (L4);
  an MCP server is an L5 tool; an MCP client lives in an L1 app or L3 SDK.
- A2A: steward (Linux Foundation), spec version, relation to IBM's Agent Communication Protocol (merged?), Agent
  Cards.
- Two different "ACP"s: Agent Client Protocol (Zed, editor<->agent) and Agentic Commerce Protocol (OpenAI/Stripe);
  plus the retired IBM Agent Communication Protocol. Keep them apart by full name.
- function-calling is a convention per model API, not one standard: document the JSON-Schema-based shapes of
  OpenAI, Anthropic and Gemini and the "strict"/structured-output variants.
- Sandboxes: what isolation technology each uses (Firecracker microVM, gVisor, containers) with source; this
  links down to L13 (slugs firecracker, gvisor, docker, kubernetes exist in area-compute).
- Vector DBs: open-source vs cloud-only (Pinecone), embedded vs server, license changes.
- Open-source vs cloud of the same thing (Langfuse OSS vs Langfuse Cloud, Qdrant vs Qdrant Cloud): one page,
  operated_by: hybrid, say which parts are which.

## Acceptance
2 layer pages, >=31 product pages with full frontmatter, >=4 compare pages, link check clean for your pages,
reports/area-protocols-tools.md written (and reports/area-protocols-tools-urls.md by the Haiku agent).
