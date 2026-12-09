# Researcher brief: area-frameworks-s1 (L3 vendor agent SDKs)

Rules (every agent): working dir <workdir>. Today is 2026-12-08. Do the work yourself; never
start agents, never use the Task tool. One plain command per Bash call (no `;`, `&&`, pipes, `2>&1`). Write only
inside wiki/ai-stack/ and reports/, paths relative to the working dir. Primary sources first (vendor docs, GitHub
repos/READMEs/LICENSE/releases, PyPI, npm). Every claim gets a source URL and access date. Evidence levels: VERIFIED
(you read it in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED
(source failed/404; never write "not supported" because a page failed). Never invent a product, feature, version
or date; write "unknown". Compare only within one layer. A vendor is not a product. No secrets, no private details.

You are researcher area-frameworks-s1 for the AI Stack wiki, area area-frameworks (layer L3 Orchestration SDK /
framework). Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

L3 definition: code libraries / runtimes a developer imports or self-hosts to build the agent loop (model calls,
tool dispatch, state, handoffs, multi-agent graphs). NOT L3: the hosted service that runs agents for you (L6), the
protocol (L4), the model API (L7), a finished app (L1).

Items (slug | product | layer | also_layers | what to pin down | starting URLs):
1. openai-agents-sdk | OpenAI Agents SDK (Python + JS/TS) | L3 | [] | Python and TS versions+dates, license, handoffs,
   guardrails, sessions, tracing, MCP, model-agnostic (LiteLLM / other providers), relation to Responses API (L7/L6) and
   AgentKit/Agent Builder (L6, not this page) | https://github.com/openai/openai-agents-python ,
   https://openai.github.io/openai-agents-python/
2. claude-agent-sdk | Claude Agent SDK (Python + TS) | L3 | [] | renamed from Claude Code SDK (date + source); it is the
   harness that powers Claude Code; built-in tools, permissions, hooks, subagents, context compaction, MCP; license
   (check the repo LICENSE / terms carefully); NOT the Anthropic client SDKs (L7) and NOT Claude Managed Agents (L6) |
   https://docs.claude.com/en/api/agent-sdk/overview , https://github.com/anthropics/claude-agent-sdk-python
3. google-adk | Google Agent Development Kit (ADK) (Python, Java, Go, TS?) | L3 | [] | languages actually released,
   versions, A2A + MCP support, deploy target Gemini Enterprise Agent Runtime (ex Vertex AI Agent Engine; L6) / Cloud
   Run | https://github.com/google/adk-python , https://google.github.io/adk-docs/
4. strands-agents | Strands Agents (AWS) | L3 | [] | Python/TS, model providers, MCP, A2A, deploy to Bedrock AgentCore
   (L6) | https://github.com/strands-agents/sdk-python , https://strandsagents.com/
5. microsoft-agent-framework | Microsoft Agent Framework (.NET + Python) | L3 | [] | GA or preview status with date;
   it is the successor that unifies Semantic Kernel and AutoGen (Microsoft source + date); workflows, A2A, MCP, deploy to
   Azure AI Foundry Agent Service (L6) | https://github.com/microsoft/agent-framework ,
   https://learn.microsoft.com/en-us/agent-framework/overview/agent-framework-overview
6. semantic-kernel | Semantic Kernel | L3 | [] | current status relative to Microsoft Agent Framework (maintenance?
   migration guide?), languages, versions | https://github.com/microsoft/semantic-kernel
7. autogen | AutoGen (Microsoft) | L3 | [] | maintenance status vs Agent Framework (README notice + date), v0.4+
   architecture (Core/AgentChat), AG2 community fork (mention as plain text) | https://github.com/microsoft/autogen

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity,
vendor) — role is `sdk-framework`, operated_by usually `self-hosted`; a "Where it sits" block; a Capabilities
table of 5-9 rows (columns: capability | detail | evidence | source), each with evidence level and a source URL +
access date 2026-12-08. Include rows for: languages, model-agnostic (which L7 providers), MCP support, A2A support,
state/persistence, multi-agent pattern, tracing/observability, and latest stable version + release date (from GitHub
releases / PyPI / npm with URL). Then "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first).
Maturity in frontmatter is one of GA | beta | preview | deprecated | unknown; on the page give the date and source.
License from the repo's LICENSE file. Check the product's CURRENT name, owner and status as of December 2026
(renames, maintenance mode, deprecations are common; say so on the page, keep the slug). If you cannot confirm a
product from a primary source, write a short stub that says so; never invent.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else plain text:
- Layers: l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l1-application
- Own slice + L3 peers: openai-agents-sdk, claude-agent-sdk, google-adk, strands-agents, microsoft-agent-framework,
  semantic-kernel, autogen, langgraph, langchain, llamaindex, crewai, pydantic-ai, mastra, vercel-ai-sdk, smolagents, agno
- L4: mcp, a2a, ag-ui, function-calling, openai-compatible-api, otel-genai
- L5: e2b, langsmith, langfuse, arize-phoenix, mem0
- L6: claude-managed-agents, bedrock-agentcore, gemini-enterprise-agent-runtime, azure-ai-foundry-agent-service,
  openai-agentkit, openai-responses-api, openai-assistants-api
- L7: anthropic-api, openai-api, gemini-api, vertex-ai, amazon-bedrock, azure-ai-foundry-models, litellm, openrouter
- L1: claude-code, openai-codex
Vendors: plain text, never wikilinks.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back. Work order = list
order. Budget is tight (cap $3.5): at most ~6 fetches per product. Finish with reports/area-frameworks-s1.md (pages
written, sources that failed, gaps). Your final reply is that report text.
