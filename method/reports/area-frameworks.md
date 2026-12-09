# Report: area-frameworks (L3 Orchestration SDK / framework), 2026-12-08

## Acceptance
- Layer page: wiki/ai-stack/layers/l3-orchestration-framework.md, done. It covers the definition, a boundary-test table
  against L1/L2/L4/L5/L6/L7, 11 sub-kinds, a filled comparison table (27 rows, 11 columns), depends-on and serves, the
  December 2026 status changes, and open questions.
- Product pages: 27 (25 CORE + 2 opt), all L3 with all 8 frontmatter keys, see below.
- Compare pages: 3. compare/agent-sdks.md (10 products, basics table + "what the loop gives you" table),
  compare/low-code-agent-builders.md (n8n, Dify, Langflow, Flowise), compare/voice-agent-frameworks.md (LiveKit Agents, Pipecat).
- Link check: clean for all my pages. The remaining hits are other areas' pages or CORE slugs still being written.
- URL check: reports/area-frameworks-urls.md (Haiku, 169 unique URLs). After my re-check there are 0 dead URLs (details below).

## Pages written (all L3)
- Vendor SDKs (researcher s1): openai-agents-sdk, claude-agent-sdk, google-adk, strands-agents, microsoft-agent-framework,
  semantic-kernel, autogen
- LangChain family, RAG, prompt programming (s2): langgraph, langchain, llamaindex, haystack, dspy, llama-stack
- App toolkits, crews, stateful (s3): crewai, agno, pydantic-ai, mastra, vercel-ai-sdk, smolagents, letta
- Voice and low-code (s4): livekit-agents, pipecat, n8n, dify, langflow, plus opt flowise and genkit
- Lead-written: layer page, 3 compare pages.
- Products added beyond CORE: flowise and genkit (both registry opt slugs). Nothing dropped. No new slugs created.

## Lead edits after review (with primary sources)
- claude-agent-sdk: added automatic context compaction (agent-loop.md), OpenTelemetry export (observability.md) and model
  routes (Claude only, via Anthropic API, Bedrock, Google Cloud or Foundry env vars; quickstart.md). All VERIFIED on
  code.claude.com, where the platform.claude.com SDK docs now redirect.
- n8n: the AI Agent node is built on LangChain JS. The `@n8n/n8n-nodes-langchain` package.json lists `@langchain/core`
  and `@langchain/langgraph` as dependencies. It ships MCP client nodes and an `McpTrigger` (MCP server) node.
  Both claims moved from UNVERIFIED to VERIFIED.
- pipecat: MCP client confirmed from `src/pipecat/services/mcp_service.py`. flowise: MCP tool nodes confirmed from the
  repo directory listing. Workday acquisition confirmed from the primary press release.
- microsoft-agent-framework: A2A confirmed (the README's hosting samples include A2A).
- pydantic-ai: added a guardrails and compaction row (docs index). Its A2A support is still unknown.
- langflow: LICENSE file read (MIT), so the claim no longer rests only on the README badge.
- strands-agents: the AgentCore deploy target is now confirmed through the bedrock-agentcore page (area-platforms).
- llama-stack: the Alternatives list mixed L3 and L7 products. Split it: LiteLLM is now listed separately as a peer of the L7 component.
- letta: added `also_layers: [L1]`, because Letta Code ships a terminal/desktop agent app (placement rule 1).
- Table wikilinks: other areas write `[[x|Name]]` unescaped inside tables, and the shared link checker only accepts that
  form. I normalized my pages to match.

## Worst confusions found and how they were resolved
1. **Microsoft trio.** Agent Framework 1.0 GA is dated 2026-04-03 (DevBlogs title seen in search, so SECONDARY). It is
   the successor. Semantic Kernel is still released (Python 1.48.0 on 2026-12-08), but its README says it "is now
   Microsoft Agent Framework", so it stays GA and is labelled superseded. AutoGen's README says it is archived with no
   bug or security fixes, so its maturity is deprecated (last agentchat release 0.7.5 on 2025-09-30). AG2 is mentioned
   as plain text only.
2. **Claude Agent SDK vs client SDK vs Managed Agents.** Anthropic's own overview table separates the three: the Agent SDK
   (L3), the Client SDK (L7) and Managed Agents (L6). Managed Agents is a separate hosted harness, not a place where you
   deploy Agent SDK code. Licence: the docs say Commercial Terms, but the Python repo's LICENSE file is MIT. Frontmatter
   says proprietary and the page explains the conflict.
3. **Llama Stack is now OGX** (repo `ogx-ai/ogx`, v2.0.0 on 2026-11-26). The slug stays `llama-stack` and the title
   shows the new name. The API set changed to Responses, Chat, Vector Stores and Skills. It also carries `also_layers: [L7]`.
4. **Letta changed shape.** The V1 Python REST server is retired. Current code lives in `letta-code` (harness + App
   Server). Letta Cloud stays a separate L6 page.
5. **Same-company clouds** (CrewAI AMP, LangGraph Platform, Letta Cloud) link to their L6 pages. Clouds without a page
   (Mastra Cloud, LiveKit Cloud, Pipecat Cloud, n8n/Dify/Flowise Cloud, LlamaCloud, deepset AI Platform) are plain text.
6. **Fair-code is not open source.** n8n (Sustainable Use License) and Dify (modified Apache-2.0) are written as
   `source-available` in the frontmatter, not open-source.
7. **"GA" on 0.x packages.** OpenAI Agents SDK, Claude Agent SDK and LlamaIndex are labelled GA with an explicit note
   that this is inferred: they are released and used in production, but no vendor GA statement was found.

## Weak pages (thin or many UNVERIFIED rows)
- genkit and flowise: MCP (Genkit), A2A, state and multi-agent mostly unknown.
- dspy: ReAct and MCP-tutorial rows UNVERIFIED (dspy.ai returned no readable text).
- haystack: state, multi-agent and tracing unverified; 3.0 migration notes not read.
- langflow: MCP client, state and multi-agent unknown.
- smolagents: multi-agent and persistence unknown; no release since 2026-05-29.
- A2A is unknown for about half the products. Read those cells as "not found", not as "unsupported".

## URL-check summary
The Haiku checker flagged 4 of 169 URLs:
- Workday newsroom "404": a checker artifact. Its regex cut the URL at a comma; the full URL returns 200, and I read it.
- ai-sdk.dev/llms.txt timeout: the file is about 5.8 MB. It returns 200 with a 30 s timeout.
- localhost:8321 and `https://.../mcp`: code examples, not citations.
Result: 0 dead URLs and nothing to mark UNVERIFIED.

## Notes for the overall lead
- **Table rendering.** Wikilinks with `|` inside markdown tables break GFM/Obsidian tables unless written `\|`, but the
  shared link-check regex rejects `\|`. This needs one wiki-wide decision. Either fix the regex to strip a trailing `\`,
  or render tables with escaped pipes. All areas currently use the unescaped form.
- **Vendor values are not uniform** across pages (e.g. `openai`, `crewAI, Inc.`, `Kepler Software, Inc. (Mastra)`).
  Normalize them when the vendor pages are built.
- **Scratch files.** Researchers and I left scratch downloads in reports/ (`_s3_*`, `_fw_*`, `_strip.py`, `txt.py`;
  `rm` needs approval). They are safe to delete.

## Follow-ups
- Read the MAF 1.0 devblog and the "Semantic Kernel and Microsoft Agent Framework" devblog for the official
  support/maintenance statement and the exact GA date (currently SECONDARY).
- Find the date of the Claude Code SDK to Claude Agent SDK rename (changelog), and the dates of the OGX and Letta renames.
- Fill the A2A cells: Pydantic AI (FastA2A?), ADK Python, Strands Python, OpenAI Agents SDK, LlamaIndex, LiveKit.
- Compaction / sandbox cells in compare/agent-sdks.md table 2 for ADK, CrewAI, Mastra, Agno.
- Opt pages not written: spring-ai, camel-ai, beeai-framework, koog. Also consider an AG2 page (the AutoGen fork) and
  a "Deep Agents" mention on langchain.
