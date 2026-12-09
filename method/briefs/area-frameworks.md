# Area-lead brief: area-frameworks (L3 Orchestration SDK / framework)

You are an Opus AREA LEAD named `area-frameworks`. You MAY spawn agents (via spawn.sh only): exactly 4 Sonnet
researchers (cap 3.5 each) and 1 Haiku URL checker (cap 0.8). FIRST read briefs/area-common.md: it is the rest
of this brief (workflow, spawn/wait usage, researcher template, slug registry, link check).

## Your pages
- Layer page (you write it): layers/l3-orchestration-framework.md.
  Definition: code libraries / runtimes a developer imports or self-hosts to build the agent loop (model calls,
  tool dispatch, state, handoffs, multi-agent graphs). NOT L3: the hosted service that runs the agent for you
  (L6), the protocol (L4), the model API (L7), a finished app (L1). Sub-kinds: vendor agent SDKs (OpenAI Agents SDK,
  Claude Agent SDK, Google ADK, Strands, Microsoft Agent Framework), graph/workflow frameworks (LangGraph,
  LlamaIndex Workflows), role/crew frameworks (CrewAI, AutoGen, Agno), typed/app toolkits (Pydantic AI, Mastra,
  Vercel AI SDK), prompt-programming (DSPy), RAG pipelines (Haystack, LlamaIndex), voice/realtime (LiveKit Agents,
  Pipecat), low-code builders (n8n, Dify, Langflow), stateful agent servers (Letta, Llama Stack).
  Comparison table columns: product, vendor, languages, license, model-agnostic? (which L7 providers), MCP
  support, A2A support, state/persistence, multi-agent pattern, managed deployment target (which L6, if any),
  maturity (latest stable version + date).
- Product pages: the area-frameworks list in the registry (CORE 25; aim 25-29 pages).
- Compare pages (you write them): compare/agent-sdks.md (the vendor SDKs + LangGraph + CrewAI + Pydantic AI +
  Mastra + Agno, same columns as above plus "what the loop gives you out of the box": built-in tools, sandbox,
  context compaction, guardrails, tracing), compare/low-code-agent-builders.md (n8n, Dify, Langflow, + opt
  Flowise), compare/voice-agent-frameworks.md (LiveKit Agents, Pipecat) if budget allows.

## Suggested slices (4 researchers)
1. Vendor SDKs: openai-agents-sdk, claude-agent-sdk, google-adk, strands-agents, microsoft-agent-framework,
   semantic-kernel, autogen
2. LangChain family and RAG: langgraph, langchain, llamaindex, haystack, dspy, llama-stack
3. App toolkits and crews: crewai, agno, pydantic-ai, mastra, vercel-ai-sdk, smolagents, letta
4. Voice and low-code: livekit-agents, pipecat, n8n, dify, langflow (+ opt flowise, spring-ai, genkit)

## Things to pin down (typical confusions in this area)
- AutoGen vs Semantic Kernel vs Microsoft Agent Framework: which is current, which is in maintenance, with the
  Microsoft source and date.
- Claude Agent SDK (the harness that powers Claude Code, renamed from Claude Code SDK) vs the Anthropic client
  SDKs (plain API clients, L7 side) vs Claude Managed Agents (L6, other area).
- OpenAI Agents SDK vs AgentKit/Agent Builder (L6 area) vs the Responses API (L7/L6 boundary).
- LangChain vs LangGraph vs LangGraph Platform / LangSmith Deployment (L6) vs LangSmith (L5).
- Google ADK vs Gemini Enterprise Agent Runtime (L6, where ADK agents deploy).
- Framework (open-source lib) vs the same company's cloud (CrewAI AMP, Letta Cloud, Dify Cloud, n8n Cloud,
  Mastra Cloud, LiveKit Cloud, Pipecat Cloud): the framework page is L3; mention the cloud in "Deploys to".
- For each: latest stable version and release date from GitHub releases / PyPI / npm (with URL), license from the
  repo's LICENSE file, MCP and A2A support from docs.

## Acceptance
1 layer page, >=25 product pages with full frontmatter, >=2 compare pages, link check clean for your pages,
reports/area-frameworks.md written (and reports/area-frameworks-urls.md by the Haiku agent).
