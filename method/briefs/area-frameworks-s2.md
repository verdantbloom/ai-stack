# Researcher brief: area-frameworks-s2 (L3 LangChain family, RAG, prompt-programming, Llama Stack)

Rules (every agent): working dir <workdir>. Today is 2026-12-08. Do the work yourself; never
start agents, never use the Task tool. One plain command per Bash call (no `;`, `&&`, pipes, `2>&1`). Write only
inside wiki/ai-stack/ and reports/, paths relative to the working dir. Primary sources first (vendor docs, GitHub
repos/READMEs/LICENSE/releases, PyPI, npm). Every claim gets a source URL and access date. Evidence levels: VERIFIED
(you read it in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED
(source failed/404; never write "not supported" because a page failed). Never invent a product, feature, version
or date; write "unknown". Compare only within one layer. A vendor is not a product. No secrets, no private details.

You are researcher area-frameworks-s2 for the AI Stack wiki, area area-frameworks (layer L3 Orchestration SDK /
framework). Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

L3 definition: code libraries / runtimes a developer imports or self-hosts to build the agent loop (model calls,
tool dispatch, state, handoffs, multi-agent graphs). NOT L3: the hosted service that runs agents for you (L6), the
protocol (L4), the model API (L7), a finished app (L1).

Items (slug | product | layer | also_layers | what to pin down | starting URLs):
1. langgraph | LangGraph (Python + JS) | L3 | [] | versions (1.x?) + dates, license, checkpointers/persistence,
   human-in-the-loop, multi-agent (supervisor/swarm), MCP adapters; keep separate: LangGraph Platform / LangSmith
   Deployment (L6, slug langgraph-platform) and LangSmith tracing (L5, slug langsmith) | https://github.com/langchain-ai/langgraph ,
   https://docs.langchain.com/oss/python/langgraph/overview
2. langchain | LangChain (Python + JS) | L3 | [] | 1.0 release (date), create_agent built on LangGraph, integrations
   packages, model-agnostic; relation to LangGraph | https://github.com/langchain-ai/langchain , https://docs.langchain.com/
3. llamaindex | LlamaIndex (incl. LlamaIndex Workflows / AgentWorkflow) (Python + TS) | L3 | [] | RAG pipeline +
   agent workflows; versions; LlamaCloud/LlamaParse are the company's hosted services (mention, not L3) |
   https://github.com/run-llama/llama_index , https://developers.llamaindex.ai/
4. haystack | Haystack (deepset) | L3 | [] | 2.x pipelines, Agent component, MCP integration, deepset AI Platform
   (hosted; mention) | https://github.com/deepset-ai/haystack , https://docs.haystack.deepset.ai/
5. dspy | DSPy (Stanford NLP) | L3 | [] | signatures/modules/optimizers (prompt-programming), ReAct module, MCP
   tools, versions | https://github.com/stanfordnlp/dspy , https://dspy.ai/
6. llama-stack | Llama Stack (Meta) | L3 | [L7?] | it is a server exposing Agents/Inference/Safety/VectorIO APIs with
   pluggable providers; decide if a distinct component really is on another layer (e.g. its OpenAI-compatible
   inference API front-end) and say so; current status/activity in 2026 | https://github.com/llamastack/llama-stack
   (check the repo location; it may also be meta-llama/llama-stack) , https://llamastack.github.io/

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
- Layers: l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server
- Own slice + L3 peers: langgraph, langchain, llamaindex, haystack, dspy, llama-stack, openai-agents-sdk,
  claude-agent-sdk, google-adk, crewai, autogen, pydantic-ai, mastra, agno, letta, microsoft-agent-framework
- L4: mcp, a2a, ag-ui, function-calling, openai-compatible-api, otel-genai
- L5: langsmith, langfuse, arize-phoenix, pinecone, weaviate, qdrant, chroma, milvus, pgvector, mem0, zep
- L6: langgraph-platform
- L7: openai-api, anthropic-api, litellm, openrouter, amazon-bedrock
- L8: vllm, ollama
Vendors: plain text, never wikilinks.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back. Work order = list
order. Budget is tight (cap $3.5): at most ~6 fetches per product. Finish with reports/area-frameworks-s2.md (pages
written, sources that failed, gaps). Your final reply is that report text.
