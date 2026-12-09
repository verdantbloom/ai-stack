# Report: area-frameworks-s2 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
langgraph.md, langchain.md, llamaindex.md, haystack.md, dspy.md, llama-stack.md. All have 8 frontmatter keys, Where it sits, Capabilities table, Limits, Run locally, Sources.

## Findings that differ from the brief
- Llama Stack was renamed OGX (repo ogx-ai/ogx, PyPI `ogx`, v2.0.0 on 2026-11-26). The API set is now Responses/Chat/Vector Stores/Skills, not Agents/Inference/Safety/VectorIO. Slug kept. Placed L3 with also_layers [L7].
- Haystack is at 3.5.0 (3.0.0 on 2026-07-20); 2.x still maintained (2.31.1).
- LlamaIndex: README says company focus moved to LlamaParse; framework still released (0.14.26, 2026-11-13) but slower.
- LangChain 1.0 and LangGraph 1.0 both on PyPI 2025-10-17. LangChain MCP now `MCPAdapter` in langchain core (v1.4.0+). LangGraph Platform is now LangSmith Deployment / Agent Server; A2A endpoint is on Agent Server only.
- DSPy README (main branch) says LM layer no longer uses LiteLLM (native "lm15"); 3.5.0 PyPI lists litellm only as an extra.

## Sources that failed or were not usable
- dspy.ai tutorials (tools, mcp): fetched but no readable text, so DSPy ReAct/MCP-tutorial rows are UNVERIFIED.
- Haystack docs HTML only partly read; haystack release notes for 3.0 not read.
- No sentence found confirming "create_agent is built on LangGraph" (marked UNVERIFIED on langchain page).

## Gaps
- A2A: unknown for LlamaIndex, Haystack, DSPy, OGX.
- npm release date for @langchain/langgraph (1.7.7) and LangChain.js / LlamaIndexTS versions not captured.
- LangGraph supervisor/swarm packages not checked. Haystack/LlamaIndex persistence and multi-agent details not verified. OGX rename date unknown; Meta's current role unknown.
- Tracing rows are thin everywhere.

## Follow-ups
- Check LangGraph supervisor/swarm repos and langgraphjs release dates.
- Read Haystack 3.0 migration notes and DSPy LM migration guide.
- Read OGX docs for Agents/Safety APIs status and providers list.
- Write langgraph-platform and langsmith pages (linked, owned by other agents).
