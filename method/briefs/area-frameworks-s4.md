# Researcher brief: area-frameworks-s4 (L3 voice/realtime and low-code builders)

Rules (every agent): working dir <workdir>. Today is 2026-12-08. Do the work yourself; never
start agents, never use the Task tool. One plain command per Bash call (no `;`, `&&`, pipes, `2>&1`). Write only
inside wiki/ai-stack/ and reports/, paths relative to the working dir. Primary sources first (vendor docs, GitHub
repos/READMEs/LICENSE/releases, PyPI, npm). Every claim gets a source URL and access date. Evidence levels: VERIFIED
(you read it in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED
(source failed/404; never write "not supported" because a page failed). Never invent a product, feature, version
or date; write "unknown". Compare only within one layer. A vendor is not a product. No secrets, no private details.

You are researcher area-frameworks-s4 for the AI Stack wiki, area area-frameworks (layer L3 Orchestration SDK /
framework). Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

L3 definition: code libraries / runtimes a developer imports or self-hosts to build the agent loop (model calls,
tool dispatch, state, handoffs, multi-agent graphs). NOT L3: the hosted service that runs agents for you (L6), the
protocol (L4), the model API (L7), a finished app (L1). Rule: the self-hostable framework/builder page is L3; the
same company's cloud (LiveKit Cloud, Pipecat Cloud, n8n Cloud, Dify Cloud, DataStax/IBM-hosted Langflow) is
mentioned under "Deploys to" as plain text.

Items (slug | product | layer | also_layers | what to pin down | starting URLs):
1. livekit-agents | LiveKit Agents (Python + Node) | L3 | [] | STT-LLM-TTS pipeline vs realtime speech models, turn
   detection, WebRTC transport via LiveKit server (self-host or LiveKit Cloud), telephony/SIP, MCP, version 1.x + date,
   license | https://github.com/livekit/agents , https://docs.livekit.io/agents/
2. pipecat | Pipecat (Daily) | L3 | [] | frame pipeline, transports (Daily WebRTC, websockets, SmallWebRTC), Pipecat
   Flows, Pipecat Cloud (mention), MCP, version + date, license | https://github.com/pipecat-ai/pipecat ,
   https://docs.pipecat.ai/
3. n8n | n8n (workflow automation with AI Agent nodes) | L3 | [L1?] | license is the Sustainable Use License
   (fair-code, NOT OSI open source; read LICENSE.md), AI Agent node built on LangChain JS, MCP client/server nodes,
   self-host vs n8n Cloud, version + date. Decide also_layers: if it is also a finished end-user app say L1, else [] |
   https://github.com/n8n-io/n8n , https://docs.n8n.io/advanced-ai/
4. dify | Dify (LangGenius) | L3 | [L1?] | visual agentic-workflow builder + RAG + app publishing; license (Dify Open
   Source License, Apache-2.0-based with extra conditions; read LICENSE), MCP, plugins, version + date, Dify Cloud |
   https://github.com/langgenius/dify , https://docs.dify.ai/
5. langflow | Langflow | L3 | [] | owner history (DataStax, acquired by IBM — verify date and source), visual builder,
   flows as API / MCP server, license, version + date | https://github.com/langflow-ai/langflow , https://docs.langflow.org/
6. (opt, only if budget remains) flowise | Flowise | L3 | [] | owner (acquired by Workday? verify), license, MCP |
   https://github.com/FlowiseAI/Flowise
7. (opt, only if budget remains) genkit | Genkit (Google/Firebase) | L3 | [] | JS/Go/Python status, MCP, version |
   https://github.com/firebase/genkit

For a low-code builder, operated_by is usually `hybrid` (self-host or vendor cloud) — choose and justify.
Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity,
vendor) — role is `sdk-framework`; a "Where it sits" block; a Capabilities table of 5-9 rows (columns: capability |
detail | evidence | source), each with evidence level and a source URL + access date 2026-12-08. Include rows for:
languages / how you build (code vs visual), model-agnostic (which L7 providers), MCP support, A2A support,
state/persistence, multi-agent pattern, latest stable version + release date (from GitHub releases / PyPI / npm
with URL). Voice frameworks: also transport, STT/TTS providers, latency features. Then "Limits and gotchas";
"Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity in frontmatter is one of GA | beta | preview |
deprecated | unknown; on the page give the date and source. License from the repo's LICENSE file. Check the
product's CURRENT name, owner and status as of December 2026 (renames, acquisitions are common; say so on the page,
keep the slug). If you cannot confirm a product from a primary source, write a short stub that says so; never invent.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else plain text:
- Layers: l0-end-user-surface, l1-application, l3-orchestration-framework, l4-protocols, l5-tools-services,
  l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server
- Own slice + L3 peers: livekit-agents, pipecat, n8n, dify, langflow, langchain, langgraph, llamaindex, crewai,
  openai-agents-sdk, google-adk, vercel-ai-sdk (flowise, genkit only if you wrote them)
- L4: mcp, a2a, function-calling, openai-compatible-api
- L5: pinecone, weaviate, qdrant, chroma, pgvector, langfuse, langsmith
- L7: openai-api, anthropic-api, gemini-api, litellm, openrouter
- L8: ollama, vllm
Vendors: plain text, never wikilinks.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back. Work order = list
order. Budget is tight (cap $3.5): at most ~6 fetches per product. Finish with reports/area-frameworks-s4.md (pages
written, sources that failed, gaps). Your final reply is that report text.
