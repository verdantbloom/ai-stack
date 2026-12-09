# Researcher brief: area-protocols-tools-s1 (L4 protocols)

You are researcher area-protocols-tools-s1 for the AI Stack wiki (a new section of wiki.verdantbloom.bar at
/ai-stack/), area area-protocols-tools. Working dir: <workdir>. Today is 2026-12-08.
Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

Rules: do the work yourself (no Task tool, no background agents, no spawning). One plain command per Bash call
(no `;`, `&&`, pipes). Write only inside wiki/ai-stack/ and reports/. Primary sources first (spec sites, GitHub
repos, vendor docs). Every claim gets a source URL + access date 2026-12-08 and an evidence level: VERIFIED (read
in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED (source
failed/404; never conclude "not supported" from a failed fetch). Never invent a product, feature, version or date;
write "unknown". No marketing adjectives. Compare only within one layer.

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license,
maturity, vendor); first paragraph says what it is, who runs it, and what it is NOT; a "Where it sits" block; a
Capabilities table of 5-9 rows (capability | detail | evidence | source), each with evidence level and source URL +
access date; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity carries a
date and source. Check the CURRENT name, owner/steward and status as of December 2026; say so on the page, keep
the slug. If you cannot confirm something from a primary source, say "unknown"; never invent.

These are PROTOCOL pages: layer: L4, role: protocol, vendor: the steward (e.g. "Agentic AI Foundation (Linux
Foundation)" if verified), operated_by: usually hybrid (a spec is implemented both by hosted services and
self-hosted/local software; explain in the first paragraph). license: the spec/SDK licence if stated. In the
Capabilities table always cover: what it connects to what, current spec version + date, transport(s), auth
model, reference SDKs, notable adopters (each adopter with its own source). Also put a line
"Implemented by:" in "Where it sits" listing implementers (links only to registry slugs below).

Items (work in this order):
1. mcp | Model Context Protocol | L4 | [] | current spec revision and its date (revisions are dated, e.g.
   2025-06-18, 2025-11-25; check for any newer one), transports (stdio, Streamable HTTP; SSE deprecated),
   authorization (OAuth 2.1-based), primitives (tools, resources, prompts, sampling, elicitation, tasks?), the MCP
   Registry, governance: Anthropic created it Nov 2024; check and cite the move to the Linux Foundation /
   Agentic AI Foundation (AAIF), MCP Apps extension. Note: MCP is the protocol (L4); an MCP server is an L5 tool;
   an MCP client lives in an L1 app or L3 SDK. | https://modelcontextprotocol.io/specification ,
   https://github.com/modelcontextprotocol
2. a2a | Agent2Agent Protocol (A2A) | L4 | [] | steward (Linux Foundation project since 2025?), spec version,
   Agent Cards, transports (JSON-RPC over HTTP, gRPC, REST), relation to IBM's Agent Communication Protocol
   (merged into A2A? cite). Name the IBM protocol by full name only, never "ACP". | https://a2a-protocol.org ,
   https://github.com/a2aproject/A2A
3. ag-ui | AG-UI (Agent-User Interaction Protocol) | L4 | [] | steward (CopilotKit), event types, transports,
   adopters/integrations, relation to MCP Apps / A2UI | https://docs.ag-ui.com , https://github.com/ag-ui-protocol/ag-ui
4. agent-client-protocol | Agent Client Protocol (Zed) | L4 | [] | editor<->coding-agent protocol, JSON-RPC over
   stdio, steward (Zed Industries; check for JetBrains co-stewardship), adopters (Zed, JetBrains, Neovim plugins,
   Gemini CLI, Claude Code adapter...). Must NOT be confused with Agentic Commerce Protocol (OpenAI/Stripe) or
   IBM's Agent Communication Protocol: write all names in full and add a disambiguation line. |
   https://agentclientprotocol.com , https://github.com/agentclientprotocol/agent-client-protocol
5. openapi | OpenAPI Specification (as tool specs) | L4 | [] | OAS current version (3.1.x / 3.2?) + date, OpenAPI
   Initiative (Linux Foundation), how it is used to define agent tools (GPT Actions, OpenAPI toolsets in
   frameworks, OpenAPI->MCP converters) with sources | https://spec.openapis.org/oas/latest.html ,
   https://www.openapis.org
6. function-calling | Function calling / tool-calling schemas | L4 | [] | NOT one standard: a convention per model
   API. Document the JSON-Schema-based shapes of OpenAI (tools/function, strict: true, Structured Outputs),
   Anthropic (tools with input_schema, tool_use/tool_result blocks, strict tool use if documented), Gemini
   (functionDeclarations, OpenAPI-subset schema). Show a small table comparing them. vendor: "none (per-provider
   convention)". | https://platform.openai.com/docs/guides/function-calling ,
   https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview , https://ai.google.dev/gemini-api/docs/function-calling
7. openai-compatible-api | OpenAI-compatible API (Chat Completions / Responses wire format) | L4 | [] | de-facto
   protocol: which independent products implement /v1/chat/completions (vLLM, Ollama, llama.cpp server, LiteLLM,
   OpenRouter, Gemini's OpenAI compatibility, Anthropic's OpenAI SDK compatibility...), each with source; Open
   Responses spec if it exists (verify); what usually differs between implementations. The vendor's service
   itself is L7 (openai-api), not this page. vendor: "OpenAI (de facto; no formal steward)" unless you find otherwise.
8. otel-genai | OpenTelemetry GenAI semantic conventions | L4 | [] | status (Development/experimental?), version
   of semantic-conventions, attributes (gen_ai.*), spans for agents/tools, steward (OpenTelemetry / CNCF), adopters
   (Langfuse, Arize Phoenix/OpenInference, Datadog, LangSmith...), relation to OpenInference and OpenLLMetry |
   https://opentelemetry.io/docs/specs/semconv/gen-ai/

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to the slugs listed here or pages you wrote; everything else plain text.
Layer slugs: l1-application, l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform,
l7-model-api-gateway, l8-inference-server.
Product slugs you may link: mcp, a2a, ag-ui, openapi, function-calling, openai-compatible-api,
agent-client-protocol, otel-genai, playwright-mcp, composio, langfuse, langsmith, arize-phoenix, braintrust,
claude-apps, chatgpt, cursor, claude-code, gemini-cli, openai-codex, github-copilot, openai-agents-sdk, claude-agent-sdk, google-adk, langgraph, crewai, microsoft-agent-framework,
pydantic-ai, mastra, vercel-ai-sdk, openai-api, anthropic-api, gemini-api, vllm, ollama, llama-cpp, litellm,
openrouter, sglang.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back to the end. Budget
is tight (cap $3.5): at most ~6 fetches per item. Finish with reports/area-protocols-tools-s1.md (pages written,
sources that failed, gaps). Your final reply: the report text.
