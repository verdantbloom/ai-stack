# Researcher brief: area-protocols-tools-s2 (L5 sandboxes, browsers, web search/crawl)

You are researcher area-protocols-tools-s2 for the AI Stack wiki (a new section of wiki.verdantbloom.bar at
/ai-stack/), area area-protocols-tools. Working dir: <workdir>. Today is 2026-12-08.
Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

Rules: do the work yourself (no Task tool, no background agents, no spawning). One plain command per Bash call
(no `;`, `&&`, pipes). Write only inside wiki/ai-stack/ and reports/. Primary sources first (vendor docs, GitHub
repos/READMEs, pricing/limits pages). Every claim gets a source URL + access date 2026-12-08 and an evidence level:
VERIFIED (read in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc),
UNVERIFIED (source failed/404; never conclude "not supported" from a failed fetch). Never invent a product,
feature, version, price or date; write "unknown". No marketing adjectives. Compare only within one layer.

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license,
maturity, vendor); first paragraph says what it is, who runs it (operated_by), and what it is NOT; a "Where it
sits" block; a Capabilities table of 5-9 rows (capability | detail | evidence | source), each with evidence level
and source URL + access date; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first).
Maturity carries a date and source. Check the CURRENT name, owner and status as of December 2026 (renames,
acquisitions are common; say so on the page, keep the slug).

All items are layer: L5, role: supporting-service (playwright-mcp and browser-use may be role: library if that
fits better; say why). operated_by: provider-managed | self-hosted | local | hybrid. If the same thing exists as
open source AND as a cloud (E2B OSS infra vs E2B cloud, Browser Use library vs Browser Use Cloud, Firecrawl OSS vs
cloud), use ONE page, operated_by: hybrid, and say which parts are which and their licences.
In every Capabilities table cover: isolation/runtime technology or how it works, MCP server available? (official
or not, with source), license, key limits (session length, rate limits, concurrency, free tier) with source.

Items (work in this order):
1. e2b | E2B | L5 | [] | isolation tech (Firecracker microVMs? cite), session length limits, SDKs, self-host
   option (infra repo, licence), MCP server | https://e2b.dev/docs , https://github.com/e2b-dev/E2B
2. daytona | Daytona | L5 | [] | pivot from dev environments to AI sandboxes (2025), isolation tech (containers?
   cite), licence (AGPL-3.0?), self-host, MCP server | https://www.daytona.io/docs , https://github.com/daytonaio/daytona
3. browserbase | Browserbase | L5 | [] | hosted headless browsers, session limits, Stagehand relation (Stagehand is
   a separate opt slug; mention as plain text), MCP server | https://docs.browserbase.com
4. playwright-mcp | Playwright MCP (Microsoft) | L5 | [] | MCP server exposing Playwright browser automation via
   accessibility snapshots; runs locally; licence; tool list | https://github.com/microsoft/playwright-mcp
5. browser-use | Browser Use | L5 | [L3?] | open-source Python library for LLM browser agents + Browser Use Cloud;
   decide whether it has an L3 component (it is itself an agent loop) and explain; licence | 
   https://github.com/browser-use/browser-use , https://docs.browser-use.com
6. firecrawl | Firecrawl | L5 | [] | scrape/crawl/map/search/extract endpoints, licence of OSS (AGPL-3.0?), what
   self-host lacks vs cloud, MCP server | https://docs.firecrawl.dev , https://github.com/firecrawl/firecrawl
7. tavily | Tavily | L5 | [] | search/extract/crawl API for agents; ownership status in 2026 (check for any
   acquisition, e.g. by Nebius - verify, cite); free tier; MCP server | https://docs.tavily.com
8. exa | Exa | L5 | [] | neural/embedding search API, endpoints (search, contents, answer, research), MCP server,
   rate limits | https://docs.exa.ai

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to the slugs listed here or pages you wrote; everything else plain text.
Layer slugs: l3-orchestration-framework, l4-protocols, l5-tools-services, l13-driver-os-container,
l14-compute-infrastructure.
Product slugs you may link: e2b, daytona, browserbase, playwright-mcp, browser-use, firecrawl, tavily, exa,
brave-search-api, modal (serverless GPU with sandbox API, L14 also L5), mcp, composio, firecracker, gvisor, docker,
kubernetes, langchain, langgraph, llamaindex, openai-agents-sdk, claude-agent-sdk, crewai, claude-code, cursor.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back to the end. Budget
is tight (cap $3.5): at most ~6 fetches per item. Finish with reports/area-protocols-tools-s2.md (pages written,
sources that failed, gaps). Your final reply: the report text.
