# Report: area-protocols-tools (L4 Protocols / interop, L5 Tools and supporting services)

Date: 2026-12-08. Lead: area-protocols-tools (Opus). Researchers: area-protocols-tools-s1..s4 (Sonnet, actual
cost $0.92 / $1.25 / $0.95 / $1.00), URL checker area-protocols-tools-urls (Haiku, $0.01).

## Acceptance status
- Layer pages: 2/2 written, comparison tables filled (L4: one table, 9 rows; L5: seven tables, one per sub-kind).
- Product pages: 33 (31 CORE + 2 optional), all with the 8 frontmatter keys (checked by script).
- Compare pages: 5 (agent-protocols, code-sandboxes, vector-databases, agent-observability, web-search-apis).
- Link check: no missing link targets in any page of this area.
- URL check: reports/area-protocols-tools-urls.md (213 unique URLs, 190 x 200, 2 dead, rest bot-blocked/auth/local).

## Pages written
### Layers
- layers/l4-protocols.md, layers/l5-tools-services.md

### L4 Protocols (9)
mcp, a2a, ag-ui, agent-client-protocol, openapi, function-calling, openai-compatible-api, otel-genai (s1);
agentic-commerce-protocol (optional, written by the lead).

### L5 Tools and supporting services (24)
- Web search / crawl: tavily, exa, brave-search-api, firecrawl
- Code sandboxes: e2b, daytona (Modal is area-compute's page, L14 also L5)
- Browsers: browserbase, playwright-mcp, browser-use (also L3)
- Vector DBs: pinecone, weaviate, qdrant, chroma, milvus, pgvector, lancedb
- Memory: mem0, zep
- Tracing / eval: langsmith, langfuse, arize-phoenix, braintrust, promptfoo (optional)
- Integration hubs: composio

### Compare pages
compare/agent-protocols.md, compare/code-sandboxes.md (incl. Anthropic / OpenAI / Gemini hosted code execution as
plain text, sourced by the lead from primary docs), compare/vector-databases.md, compare/agent-observability.md,
compare/web-search-apis.md.

## Products added / dropped
- Added (optional slugs from the registry): agentic-commerce-protocol (lead, from the spec repo README), promptfoo (s4).
- Not written: ap2 (mentioned as plain text on the L4 page and the Agentic Commerce Protocol page), llms-txt,
  stagehand, weave, nemo-guardrails, unstructured.
- No new slugs outside the registry.

## Main findings (status changes as of 2026-12-08)
- MCP: latest revision 2026-07-28 (removes sessions and the `initialize` handshake; roots/sampling deprecated;
  tasks moved to an extension). Donated to the Agentic AI Foundation (Linux Foundation) 2025-12-09 (SECONDARY).
- A2A: 1.0.0 (2026-03-12), 1.0.1; AAIF Growth Stage project since 2026-08-27; IBM's Agent Communication Protocol
  announced as merging into A2A 2025-08-29 (SECONDARY).
- Agent Client Protocol: governance page (read by the lead) says it is jointly governed by Zed and JetBrains on an
  interim basis, aiming for a foundation. The researcher had left the steward as "unknown"; fixed.
- Gemini function calling: the current docs page shows the Interactions API (`/v1beta/interactions`, flat
  `{"type":"function",...}` tools, `function_call` / `function_result` with `call_id`), close to OpenAI's
  Responses shape. The researcher had only the older generateContent shape from search summaries; the lead
  re-read the page and added both shapes to the table.
- Ownership changes: Langfuse -> ClickHouse (announced 2026-01-16); Tavily -> Nebius (announced 2026-02-10);
  promptfoo -> OpenAI (announced 2026-03-09). Daytona's public AGPL repo frozen since June 2026 (development moved
  private). E2B's self-host repo renamed to e2b-dev/runtime. Exa retired its Research API 2026-04-01.
- Licences to note: Arize Phoenix is Elastic License 2.0 (not OSI); Weaviate is BSD-3-Clause plus an enterprise
  `wl/` directory; Langfuse is MIT with `ee/` carve-outs; Firecrawl server AGPL-3.0.

## Worst confusions found and how they were resolved
1. Three "ACP"s: Agent Client Protocol, Agentic Commerce Protocol, IBM Agent Communication Protocol. Every page uses
   the full name; disambiguation lines on agent-client-protocol, agentic-commerce-protocol, the L4 layer page and
   compare/agent-protocols.
2. Protocol vs implementation: MCP (L4) vs MCP servers (L5: Playwright MCP, vendor MCP endpoints) vs MCP clients
   (L1/L3). Stated on the layer page and MCP page.
3. Cross-layer "alternatives": zep and mem0 listed Letta (an L3 framework) and vector DBs (another L5 sub-kind) as
   same-layer alternatives. Fixed: only memory stores remain as alternatives; Letta/vector DBs are now neighbours.
4. Model-API built-in tools (code execution, web search) vs L5 products: kept on L7 pages, mentioned only as plain
   text contrast in compare/code-sandboxes.
5. Browser Use: placed L5 (primary) with also_layers L3 because the library contains its own agent loop; role library.

## Lead fixes and upgrades after review
- agent-client-protocol: vendor/steward set from the governance page (VERIFIED).
- function-calling: Anthropic strict-tool-use row upgraded to VERIFIED; Gemini row rewritten from the current page.
- mem0: official hosted MCP server `mcp.mem0.ai` confirmed from docs llms.txt (was UNVERIFIED).
- qdrant: filterable HNSW confirmed from the indexing docs page.
- e2b: Firecracker link now points to the L13 layer (was labelled L14).
- zep: Community Edition deprecation source returns 404; row downgraded to UNVERIFIED.

## Weak pages (most UNVERIFIED / unknown cells)
- lancedb (index types, MCP, limits unknown), zep (pricing, CE status), braintrust (several rows only from search
  snippets), brave-search-api (per-request prices SECONDARY), ag-ui (docs site not read; auth unknown),
  otel-genai (opentelemetry.io failed; status from secondary articles), weaviate/qdrant/milvus (max dims and cloud
  free-tier numbers unknown).

## URL-check summary
- Dead (2): github.com/ollama/ollama/blob/main/docs/openai.md (openai-compatible-api; already marked UNVERIFIED on
  the page), help.getzep.com/ce-deprecation-notice (zep; row downgraded to UNVERIFIED).
- Unchecked (bot-blocked/auth): 13 api.github.com URLs (403, rate limit), techcrunch (403), LangSmith OTLP
  endpoint (401, auth-gated by design).
- MCP endpoints (browserbase 400, exa 405, tavily 405) reject plain GET; expected for MCP, not dead.
- 4 localhost example URLs (not public links).

## Notes for the overall lead
- The wiki-wide link check prints many misses from area-surface pages (l0, l1, l2 layer pages, compare/chat-apps,
  coding-agents, agent-definition-formats): their table links use `\|` escaping, so the checker reads the slug as
  `.../claude-apps\`. Not this area's pages. This area uses plain `[[...|Name]]` inside tables per
  page-format.md; one convention should be chosen wiki-wide, depending on the renderer.
- wiki/ai-stack/about.md links to `ai-stack/index`, which does not exist yet.

## Follow-ups
- Pages: ap2, stagehand, llms-txt, nemo-guardrails; a "Docker MCP Catalog / MCP gateways" page (E2B uses it).
- Verify: Open Responses governance; Ollama and SGLang OpenAI-compat docs; Datadog/LangSmith OTel GenAI mapping;
  Daytona container runtime and pricing; Modal sandbox session limits; Pinecone max dimensions; Weaviate `wl/`
  licence introduction date; Zep CE status from a live primary page; promptfoo acquisition closing.
- Re-read docs.ag-ui.com and opentelemetry.io GenAI pages once reachable to upgrade SECONDARY rows.
