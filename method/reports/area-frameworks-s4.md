# Report: area-frameworks-s4

## Pages written (wiki/ai-stack/products/)
livekit-agents, pipecat, n8n (also L1), dify (also L1), langflow, flowise, genkit. All 7 items done.

## Key facts
- LiveKit Agents (Apache-2.0; models under LiveKit Model License): Python 1.9.1, 2026-12-02. Node core version unknown.
- Pipecat (BSD-2-Clause): v1.18.0, 2026-12-05.
- n8n: Sustainable Use License v1.0 (fair-code, not OSI); n8n@3.5.4, 2026-12-07.
- Dify: modified Apache-2.0 (multi-tenant + logo conditions); v1.20.0, 2026-11-18.
- Langflow: MIT per README badge; PyPI 1.13.5; GitHub shows v1.14.0 entry 2026-12-08. IBM acquired DataStax (announced 2025-02-25, close reported 2025-05-28; SECONDARY).
- Flowise: Apache-2.0; acquired by Workday, announced 2025-08-14; newest feed release flowise-ui@3.1.4, 2026-07-29.
- Genkit: Apache-2.0; JS/Go prod, Python beta, Dart preview; npm 1.45.0.

## Sources that failed / not usable
- GitHub REST API rate-limited after first calls (n8n node listing lost); used raw files, atom feeds, PyPI and npm instead.
- docs.n8n.io/advanced-ai returned nothing readable via curl.
- docs.livekit.io, docs.pipecat.ai, docs.dify.ai, genkit.dev not fetched; firebase/genkit releases.atom returned nothing usable.
- Langflow MCP docs page fetched but only a title match was seen.

## Gaps (all marked unknown/UNVERIFIED on the pages)
- n8n: AI Agent node on LangChain JS, MCP client/server nodes. Dify: plugins, provider list, MCP-server export.
- Pipecat: MCP, latency features. LiveKit: A2A, persistence. A2A for all seven. Flowise/Genkit: MCP, providers.
- Langflow LICENSE file itself not read (badge only). Dify release stable/prerelease flag not checked.
- Genkit and LiveKit Node release dates not captured.

## Follow-ups
- Fetch docs pages for MCP/A2A rows with a browser-capable fetcher (or authenticated `gh`).
- Confirm the IBM close date from an IBM primary source.
- Link checks: pages link to layer/product slugs given in the brief (l1-application, chroma, ollama, langchain, google-adk); l1-application may not exist yet.
