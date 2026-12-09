# Researcher brief: area-protocols-tools-s4 (L5 memory, tracing/eval, integration hubs, search)

You are researcher area-protocols-tools-s4 for the AI Stack wiki (a new section of wiki.verdantbloom.bar at
/ai-stack/), area area-protocols-tools. Working dir: <workdir>. Today is 2026-12-08.
Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

Rules: do the work yourself (no Task tool, no background agents, no spawning). One plain command per Bash call
(no `;`, `&&`, pipes). Write only inside wiki/ai-stack/ and reports/. Primary sources first (vendor docs, GitHub
repos/READMEs, LICENSE files, pricing pages). Every claim gets a source URL + access date 2026-12-08 and an
evidence level: VERIFIED (read in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no
technical doc), UNVERIFIED (source failed/404; never conclude "not supported" from a failed fetch). Never invent a
product, feature, version, price or date; write "unknown". No marketing adjectives. Compare only within one layer.

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license,
maturity, vendor); first paragraph says what it is, who runs it (operated_by), and what it is NOT; a "Where it
sits" block; a Capabilities table of 5-9 rows (capability | detail | evidence | source), each with evidence level
and source URL + access date; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first).
Maturity carries a date and source. Check the CURRENT name, owner and status as of December 2026 (renames,
acquisitions are common, e.g. Langfuse ownership; say so on the page, keep the slug).

All items are layer: L5, role: supporting-service. operated_by: provider-managed | self-hosted | local | hybrid.
Open source + cloud of the same thing (Langfuse OSS vs Langfuse Cloud, Arize Phoenix vs Arize AX, Zep vs
Graphiti) = ONE page, operated_by: hybrid; say which parts are which and their licences (note "open core" /
enterprise-edition directories). In every Capabilities table cover: what it does, OpenTelemetry / OTel GenAI
semantic conventions or OpenInference support (tracing tools), MCP server available? (official or not, with
source), licence, self-host option, key limits / free tier with source.

Items (work in this order):
1. langfuse | Langfuse | L5 | [] | OSS (MIT + ee/), Langfuse Cloud, OTel ingestion, prompt management, evals;
   ownership in 2026 (check for acquisition news, e.g. by ClickHouse - verify, cite) | https://langfuse.com/docs ,
   https://github.com/langfuse/langfuse
2. langsmith | LangSmith | L5 | [] | LangChain Inc's tracing/eval SaaS, self-hosted enterprise option,
   framework-agnostic SDK, OTel support. Note LangSmith Deployment (ex LangGraph Platform) is a separate L6 page
   (slug langgraph-platform, owned by another area): link it, do not describe it here | https://docs.langchain.com/langsmith
3. arize-phoenix | Arize Phoenix | L5 | [] | OSS (Elastic License 2.0?), OpenInference instrumentation,
   relation to Arize AX (commercial) | https://arize.com/docs/phoenix , https://github.com/Arize-ai/phoenix
4. braintrust | Braintrust | L5 | [] | eval + logging SaaS, hybrid deployment (data plane in your cloud),
   autoevals OSS lib, Loop? | https://www.braintrust.dev/docs
5. zep | Zep | L5 | [] | agent memory / context engineering service built on Graphiti (temporal knowledge graph,
   Apache-2.0); Zep Community Edition status (deprecated?) | https://help.getzep.com , https://github.com/getzep/graphiti
6. composio | Composio | L5 | [] | tool-integration hub (hundreds of SaaS toolkits, managed OAuth/auth), MCP
   servers, Tool Router, licence of SDK | https://docs.composio.dev , https://github.com/ComposioHQ/composio
7. brave-search-api | Brave Search API | L5 | [] | independent web index, endpoints (web, news, images,
   summarizer, AI grounding?), plans/rate limits, official MCP server | https://api-dashboard.search.brave.com/app/documentation ,
   https://brave.com/search/api/
8. (only if budget remains, cost so far < $2.8) promptfoo | promptfoo | L5 | [] | OSS eval/red-team CLI (MIT),
   ownership 2026 (check OpenAI acquisition news, cite) | https://www.promptfoo.dev/docs , https://github.com/promptfoo/promptfoo

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to the slugs listed here or pages you wrote; everything else plain text.
Layer slugs: l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform.
Product slugs you may link: langfuse, langsmith, arize-phoenix, braintrust, zep, mem0, composio,
brave-search-api, tavily, exa, firecrawl, otel-genai, mcp, langchain, langgraph, llamaindex, openai-agents-sdk,
claude-agent-sdk, crewai, langgraph-platform, letta, pgvector, qdrant.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back to the end. Budget
is tight (cap $3.5): at most ~6 fetches per item. Finish with reports/area-protocols-tools-s4.md (pages written,
sources that failed, gaps). Your final reply: the report text.
