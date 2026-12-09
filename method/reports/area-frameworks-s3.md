# Report: area-frameworks-s3 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
crewai.md, agno.md, pydantic-ai.md, mastra.md, vercel-ai-sdk.md, smolagents.md, letta.md (all L3, role sdk-framework).

## Findings worth knowing
- **Letta changed shape.** `letta-ai/letta` README now says current source is `letta-ai/letta-code` (npm `@letta-ai/letta-code`, `letta server` App Server, Agent SDK, channels); the "Letta V1 API server" (Python REST server) is retired to an `archive` branch. The brief's "REST API server + ADE" description is outdated; ADE not found in the docs index. Letta page documents this.
- **Mastra licence is split:** Apache-2.0 plus separate `ee/LICENSE` for `ee/` directories. `ee/LICENSE` not read.
- **Vercel AI SDK** is at npm 7.1.2 (published 2026-12-08); v5 2025-07-31, v6 2025-12-22, v7 2026-06-25. Has `ToolLoopAgent`, `WorkflowAgent`.
- **Pydantic AI** is at v2.79.0 (2026-12-04); v1.0.0 2025-09-05; v2.0.0 2026-06-23.
- **Agno**: v3.3.1 (2026-12-07); rename from Phidata shown by v1.0.0 (2025-01-30) release notes "launch of Agno"; README now markets a "self-managing agent platform" with Company OS. AgentOS = FastAPI runtime (VERIFIED in docs index).
- **CrewAI** 1.15.50 (2026-12-04), MIT; native MCP client and A2A client+server.
- **smolagents** latest v1.26.0 (2026-05-29), no newer release in 6 months.

## Sources that failed / not read
- Mastra release lookup `@mastra/core@1.0.0` returned 404 (1.0 date UNVERIFIED).
- No WebFetch tool, so I used curl against GitHub API, raw files, npm/PyPI and docs `llms.txt` indexes. Docs pages were mostly read through their llms.txt index lines, not full pages (marked in the tables).

## Gaps (marked UNVERIFIED on pages)
- A2A: Pydantic AI, Vercel AI SDK, smolagents, Letta (not found in the material read).
- Tracing: Vercel AI SDK, Letta. Persistence: smolagents. Multi-agent: smolagents.
- Agno model provider list; CrewAI durable state and full "no LangChain" check (only the first part of pyproject read); Mastra A2A page body; Letta rename date and Python SDK status; Agno v2.0.0 date.
- Pages were not word-counted; they are near the 350-700 word target.

## Housekeeping
- `rm` was denied, so scratch files named `reports/_s3_*` (downloaded JSON/markdown indexes) remain in reports/ and can be deleted.

## Follow-ups
- Read `ee/LICENSE` for Mastra; read Pydantic AI "A2A"/FastA2A and smolagents multi-agent docs; check Letta Agent SDK languages and Letta Cloud page (slug letta-cloud) for consistency with the retired-V1 note.
- Pages link to peers that other agents write (langgraph, langchain, autogen, claude-agent-sdk, etc.); check for dangling links.
