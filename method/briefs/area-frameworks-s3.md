# Researcher brief: area-frameworks-s3 (L3 app toolkits, crews, stateful agents)

Rules (every agent): working dir <workdir>. Today is 2026-12-08. Do the work yourself; never
start agents, never use the Task tool. One plain command per Bash call (no `;`, `&&`, pipes, `2>&1`). Write only
inside wiki/ai-stack/ and reports/, paths relative to the working dir. Primary sources first (vendor docs, GitHub
repos/READMEs/LICENSE/releases, PyPI, npm). Every claim gets a source URL and access date. Evidence levels: VERIFIED
(you read it in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED
(source failed/404; never write "not supported" because a page failed). Never invent a product, feature, version
or date; write "unknown". Compare only within one layer. A vendor is not a product. No secrets, no private details.

You are researcher area-frameworks-s3 for the AI Stack wiki, area area-frameworks (layer L3 Orchestration SDK /
framework). Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

L3 definition: code libraries / runtimes a developer imports or self-hosts to build the agent loop (model calls,
tool dispatch, state, handoffs, multi-agent graphs). NOT L3: the hosted service that runs agents for you (L6), the
protocol (L4), the model API (L7), a finished app (L1). Rule: the open-source framework page is L3; the same
company's cloud is mentioned under "Deploys to" (it is L6 or another layer, separate page or plain text).

Items (slug | product | layer | also_layers | what to pin down | starting URLs):
1. crewai | CrewAI (framework) | L3 | [] | Crews vs Flows, independent of LangChain, MCP/A2A, license, versions;
   CrewAI AMP (enterprise/cloud, slug crewai-amp, L6) is a separate page | https://github.com/crewAIInc/crewAI ,
   https://docs.crewai.com/
2. agno | Agno (ex Phidata) | L3 | [] | rename from Phidata (date), Agents/Teams/Workflows, AgentOS runtime (is it a
   self-hosted FastAPI runtime? say so), MCP/A2A, license | https://github.com/agno-agi/agno , https://docs.agno.com/
3. pydantic-ai | Pydantic AI | L3 | [] | v1 release date, typed agents, model providers, MCP client/server, A2A,
   durable execution integrations (Temporal/DBOS), Logfire tracing | https://github.com/pydantic/pydantic-ai ,
   https://ai.pydantic.dev/
4. mastra | Mastra (TypeScript) | L3 | [] | agents, workflows, memory, evals, MCP, license (check: Apache-2.0 vs Elastic
   for parts — read LICENSE), version 1.0?, Mastra Cloud (mention) | https://github.com/mastra-ai/mastra , https://mastra.ai/docs
5. vercel-ai-sdk | Vercel AI SDK (TypeScript, package `ai`) | L3 | [] | v5/v6 versions + dates, Agent abstraction,
   tool loop, providers, MCP client, UI hooks (AI SDK UI); NOT the Vercel AI Gateway (L7) |
   https://github.com/vercel/ai , https://ai-sdk.dev/docs
6. smolagents | smolagents (Hugging Face) | L3 | [] | CodeAgent (actions as Python code) vs ToolCallingAgent, sandbox
   options (E2B, Docker, etc.), MCP, versions | https://github.com/huggingface/smolagents , https://huggingface.co/docs/smolagents
7. letta | Letta (framework + self-hosted server; ex MemGPT) | L3 | [] | MemGPT origin and rename, memory blocks,
   stateful agents server with REST API, Agent Development Environment, license; Letta Cloud is a separate L6 page
   (slug letta-cloud) | https://github.com/letta-ai/letta , https://docs.letta.com/

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity,
vendor) — role is `sdk-framework`, operated_by usually `self-hosted`; a "Where it sits" block; a Capabilities
table of 5-9 rows (columns: capability | detail | evidence | source), each with evidence level and a source URL +
access date 2026-12-08. Include rows for: languages, model-agnostic (which L7 providers), MCP support, A2A support,
state/persistence, multi-agent pattern, tracing/observability, and latest stable version + release date (from GitHub
releases / PyPI / npm with URL). Then "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first).
Maturity in frontmatter is one of GA | beta | preview | deprecated | unknown; on the page give the date and source.
License from the repo's LICENSE file. Check the product's CURRENT name, owner and status as of December 2026
(renames, acquisitions, deprecations are common; say so on the page, keep the slug). If you cannot confirm a
product from a primary source, write a short stub that says so; never invent.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else plain text:
- Layers: l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server
- Own slice + L3 peers: crewai, agno, pydantic-ai, mastra, vercel-ai-sdk, smolagents, letta, langgraph, langchain,
  llamaindex, openai-agents-sdk, claude-agent-sdk, google-adk, autogen, strands-agents, dspy
- L4: mcp, a2a, ag-ui, function-calling, openai-compatible-api, otel-genai
- L5: e2b, langfuse, langsmith, arize-phoenix, braintrust, mem0, zep, pgvector
- L6: crewai-amp, letta-cloud, temporal
- L7: openai-api, anthropic-api, gemini-api, litellm, openrouter
- L8: ollama, vllm
Vendors: plain text, never wikilinks.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back. Work order = list
order. Budget is tight (cap $3.5): at most ~6 fetches per product. Finish with reports/area-frameworks-s3.md (pages
written, sources that failed, gaps). Your final reply is that report text.
