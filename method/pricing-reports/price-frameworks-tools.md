# Report: price-frameworks-tools (area lead, Opus) - pricing pass L3-L5, 2026-12-08

## Summary
- All 65 pages in the area have a "## Pricing" section. A python3 check found every section in the right format: the "Checked 2026-12-08" line, all six bold lines, the section before "## Sources", "## Sources" still there. It also compared each page with pricing/wiki-before-pricing.tgz: every pre-pass line is still present and no page shrank.
- Written by me: wiki/ai-stack/compare/pricing-l3-l5.md. It has a meters table (one row per product), the S1-S4 table for 38 metered products, Workings, "What the pricing pages don't tell you" (quoted), and links to [[ai-stack/pricing|Pricing hub]] and [[ai-stack/meters-glossary|Meters glossary]]. A script recomputed every scenario number from the page rates: pricing/reports/_pft_scen.py. It regenerates the table between the SCEN markers.
- Team: 5 Sonnet researchers and 2 Haiku clerks, all finished with no errors. The clerks could not reach web.archive.org (connection refused) from their sandbox. I could reach it, and ran one scripted old-vs-new diff for 8 pricing pages until Wayback started refusing connections too.
## Coverage (65 pages)
Evidence quality: good = no UNVERIFIED label in the section; mixed = some UNVERIFIED items but mostly VERIFIED; weak = mostly UNVERIFIED.

| product | has Pricing section | evidence quality (rows/labels in section) | pricing URL |
|---|---|---|---|
| [[ai-stack/products/agno|agno]] | yes | good (VERIFIED 6) | https://www.agno.com/pricing |
| [[ai-stack/products/autogen|autogen]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/claude-agent-sdk|claude-agent-sdk]] | yes | good (VERIFIED 3, CALCULATED 3) | https://platform.claude.com/docs/en/about-claude/pricing |
| [[ai-stack/products/cloudflare-agents|cloudflare-agents]] | yes | good (VERIFIED 8, CALCULATED 1) | https://developers.cloudflare.com/durable-objects/platform/pricing/ |
| [[ai-stack/products/crewai|crewai]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/dify|dify]] | yes | mixed (VERIFIED 8, CALCULATED 1, UNVERIFIED 3) | https://dify.ai/pricing |
| [[ai-stack/products/dspy|dspy]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/flowise|flowise]] | yes | mixed (VERIFIED 4, CALCULATED 1, UNVERIFIED 2) | https://flowiseai.com/ |
| [[ai-stack/products/genkit|genkit]] | yes | weak (VERIFIED 1, UNVERIFIED 1) | none |
| [[ai-stack/products/google-adk|google-adk]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/haystack|haystack]] | yes | mixed (VERIFIED 5, CALCULATED 1, UNVERIFIED 1) | https://www.deepset.ai/pricing |
| [[ai-stack/products/langchain|langchain]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/langflow|langflow]] | yes | weak (VERIFIED 1, UNVERIFIED 5) | none |
| [[ai-stack/products/langgraph|langgraph]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/letta|letta]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/livekit-agents|livekit-agents]] | yes | good (VERIFIED 9, CALCULATED 1) | https://livekit.io/pricing |
| [[ai-stack/products/llama-stack|llama-stack]] | yes | weak (VERIFIED 1, UNVERIFIED 1) | none |
| [[ai-stack/products/llamaindex|llamaindex]] | yes | good (VERIFIED 9, CALCULATED 4) | https://developers.llamaindex.ai/python/cloud/general/pricing/ |
| [[ai-stack/products/mastra|mastra]] | yes | mixed (VERIFIED 6, CALCULATED 1, UNVERIFIED 2) | https://mastra.ai/pricing |
| [[ai-stack/products/microsoft-agent-framework|microsoft-agent-framework]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/n8n|n8n]] | yes | mixed (VERIFIED 4, CALCULATED 1, UNVERIFIED 1) | https://n8n.io/pricing/ |
| [[ai-stack/products/openai-agents-sdk|openai-agents-sdk]] | yes | good (VERIFIED 5, CALCULATED 1) | https://platform.openai.com/docs/pricing |
| [[ai-stack/products/pipecat|pipecat]] | yes | good (VERIFIED 10, CALCULATED 1) | https://www.daily.co/pricing/pipecat-cloud/ |
| [[ai-stack/products/pydantic-ai|pydantic-ai]] | yes | good (VERIFIED 2) | https://pydantic.dev/pricing |
| [[ai-stack/products/semantic-kernel|semantic-kernel]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/smolagents|smolagents]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/strands-agents|strands-agents]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/vercel-ai-sdk|vercel-ai-sdk]] | yes | mixed (VERIFIED 7, CALCULATED 1, UNVERIFIED 1) | https://vercel.com/docs/ai-gateway/pricing |
| [[ai-stack/products/a2a|a2a]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/ag-ui|ag-ui]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/agent-client-protocol|agent-client-protocol]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/agentic-commerce-protocol|agentic-commerce-protocol]] | yes | weak (VERIFIED 1, UNVERIFIED 1) | none |
| [[ai-stack/products/function-calling|function-calling]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/mcp|mcp]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/openai-compatible-api|openai-compatible-api]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/openapi|openapi]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/otel-genai|otel-genai]] | yes | good (VERIFIED 1) | none |
| [[ai-stack/products/arize-phoenix|arize-phoenix]] | yes | mixed (VERIFIED 5, UNVERIFIED 3) | https://arize.com/pricing |
| [[ai-stack/products/braintrust|braintrust]] | yes | good (VERIFIED 5) | https://www.braintrust.dev/pricing |
| [[ai-stack/products/brave-search-api|brave-search-api]] | yes | mixed (VERIFIED 4, SECONDARY 3, CALCULATED 2, UNVERIFIED 1) | https://api-dashboard.search.brave.com/documentation/pricing |
| [[ai-stack/products/browser-use|browser-use]] | yes | good (VERIFIED 7, CALCULATED 1) | https://browser-use.com/pricing |
| [[ai-stack/products/browserbase|browserbase]] | yes | mixed (VERIFIED 7, SECONDARY 1, UNVERIFIED 1) | https://www.browserbase.com/pricing |
| [[ai-stack/products/chroma|chroma]] | yes | mixed (VERIFIED 6, CALCULATED 5, UNVERIFIED 1) | https://www.trychroma.com/pricing |
| [[ai-stack/products/composio|composio]] | yes | good (VERIFIED 10, CALCULATED 1) | https://composio.dev/pricing |
| [[ai-stack/products/daytona|daytona]] | yes | mixed (VERIFIED 6, CALCULATED 4, UNVERIFIED 3) | https://www.daytona.io/pricing |
| [[ai-stack/products/e2b|e2b]] | yes | mixed (VERIFIED 4, CALCULATED 1, UNVERIFIED 1) | https://e2b.dev/pricing |
| [[ai-stack/products/exa|exa]] | yes | good (VERIFIED 11, CALCULATED 1) | https://exa.ai/pricing |
| [[ai-stack/products/firecrawl|firecrawl]] | yes | good (VERIFIED 9, CALCULATED 2) | https://www.firecrawl.dev/pricing |
| [[ai-stack/products/inngest|inngest]] | yes | mixed (VERIFIED 8, UNVERIFIED 2) | https://www.inngest.com/pricing. |
| [[ai-stack/products/lancedb|lancedb]] | yes | mixed (VERIFIED 2, SECONDARY 1, CALCULATED 1, UNVERIFIED 1) | https://lancedb.com/pricing |
| [[ai-stack/products/langfuse|langfuse]] | yes | good (VERIFIED 6) | https://langfuse.com/pricing |
| [[ai-stack/products/langsmith|langsmith]] | yes | good (VERIFIED 7) | https://www.langchain.com/pricing |
| [[ai-stack/products/mem0|mem0]] | yes | mixed (VERIFIED 5, CALCULATED 3, UNVERIFIED 4) | https://mem0.ai/pricing |
| [[ai-stack/products/milvus|milvus]] | yes | mixed (VERIFIED 4, CALCULATED 5, UNVERIFIED 3) | https://zilliz.com/pricing |
| [[ai-stack/products/pgvector|pgvector]] | yes | good (VERIFIED 1, CALCULATED 2) | none |
| [[ai-stack/products/pinecone|pinecone]] | yes | mixed (VERIFIED 9, CALCULATED 5, UNVERIFIED 3) | https://www.pinecone.io/pricing/ |
| [[ai-stack/products/playwright-mcp|playwright-mcp]] | yes | mixed (VERIFIED 3, CALCULATED 1, UNVERIFIED 1) | none |
| [[ai-stack/products/promptfoo|promptfoo]] | yes | good (VERIFIED 3) | https://www.promptfoo.dev/pricing/. |
| [[ai-stack/products/qdrant|qdrant]] | yes | mixed (VERIFIED 5, CALCULATED 1, UNVERIFIED 4) | https://qdrant.tech/pricing/ |
| [[ai-stack/products/restate|restate]] | yes | weak (VERIFIED 1, UNVERIFIED 4) | https://restate.dev/pricing |
| [[ai-stack/products/tavily|tavily]] | yes | mixed (VERIFIED 10, CALCULATED 3, UNVERIFIED 2) | https://docs.tavily.com/documentation/api-credits.md |
| [[ai-stack/products/temporal|temporal]] | yes | good (VERIFIED-ARCHIVE 1, VERIFIED 5) | https://temporal.io/pricing |
| [[ai-stack/products/trigger-dev|trigger-dev]] | yes | good (VERIFIED 5) | https://trigger.dev/pricing. |
| [[ai-stack/products/weaviate|weaviate]] | yes | mixed (VERIFIED 7, CALCULATED 3, UNVERIFIED 4) | https://weaviate.io/pricing |
| [[ai-stack/products/zep|zep]] | yes | mixed (VERIFIED 4, CALCULATED 5, UNVERIFIED 1) | https://www.getzep.com/pricing/ |

"none" = no vendor pricing page. These are free software or open specs, and the section says so with the licence. langgraph, crewai and letta link their L6 hosted pages (langgraph-platform, crewai-amp, letta-cloud) and do not re-document them.

## Meters list (for the glossary)
| meter | vendor's name for it | products |
|---|---|---|
| per request (per 1k) | "request", "requests", "calls" | Exa, Brave Search API, Browserbase (search/fetch calls), OpenAI hosted tools (web/file search calls), Claude web search ("searches") |
| per result above a threshold | "each result above 10" | Exa |
| credits (prepaid abstract unit) | "API credit", "credits", "message credits", "Temporal Credits" | Tavily, Firecrawl, LlamaCloud, Dify, Braintrust, Zep (per Episode), Trigger.dev/E2B (dollar credits) |
| per page | "page" (scrape/parse/exported page) | Firecrawl, LlamaCloud, Exa (contents per page) |
| browser time | "browser hour" (Browserbase billed per ms; Browser Use per minute) | Browserbase, Browser Use, Firecrawl ("browser minute", 2 credits) |
| proxy traffic | "GB of proxies", "proxy GB" | Browserbase, Browser Use |
| sandbox compute | "vCPU-second", "GiB-second" (E2B); "vCPU-h", "GiB-h" (Daytona); "1 vCPU Compute / second" (Inngest) | E2B, Daytona, Inngest sandboxes, Mastra (vCPU-hours, GB-hours) |
| task compute | "compute seconds" by machine size + "invocation" | Trigger.dev |
| container session | "per 20-minute session per container"; "per hour, per container" | OpenAI Agents SDK hosted shell, Claude code execution |
| object duration | "GB-s" (Durable Objects duration, fixed 128 MB) | Cloudflare Agents |
| agent runtime minutes | "agent session minutes" (LiveKit), "active agent minute" / "reserved minute" (Pipecat Cloud) | LiveKit Agents, Pipecat |
| participant minutes | "WebRTC participant minutes" | LiveKit, Pipecat (voice/video) |
| tool call | "tool call", "trigger event", "connection" | Composio |
| workflow run | "workflow execution" (whole run), "prediction" | n8n, Flowise |
| step-level execution | "execution" (run + each step), "durable action", "Action" | Inngest, Restate, Temporal |
| history storage | "Active Storage GBh", "Retained Storage GBh" | Temporal |
| vector read/write units | "read unit (RU)", "write unit (WU)" | Pinecone |
| data scanned | "TiB queried" | Chroma |
| virtual compute unit | "vCU" (serverless), "CU-hour" (dedicated) | Zilliz Cloud (Milvus) |
| dimensions stored | "vector dimensions" | Weaviate |
| stored data | "GB-month", "GiB-month", "100 credits/GB/day" | Pinecone, Chroma, Zilliz, Weaviate, Cloudflare, LlamaCloud, Daytona (GiB-h) |
| cluster resources | CPU / memory / disk per hour | Qdrant, Zilliz dedicated |
| memory ops | "add request", "retrieval request" (Mem0); "Episode" credit per 350 bytes (Zep) | Mem0, Zep |
| tracing volume | "billable unit" (Langfuse: trace+observation+score), "base trace"/"extended trace" (LangSmith), "spans" (Arize AX), "processed data GB" (Braintrust), "telemetry records" (Logfire), "observability events" (Mastra), "observability entries" (LiveKit), "span data GB" (Inngest) | Langfuse, LangSmith, Arize, Braintrust, Pydantic Logfire, Mastra, LiveKit, Inngest |
| evaluation | "scores", "probe" | Braintrust, Inngest, Promptfoo |
| abstract dollar unit | "LSU" (1 LSU = $1) | LangSmith |
| seat | "seat", "user", "team member" | LangSmith, Agno, Inngest, Logfire, Flowise, Trigger.dev |
| plan minimum | "minimum usage", "minimum", "base fee" | Pinecone ($50/$500), Weaviate ($45), Cloudflare ($5), Temporal Business ($500) |
| gateway add-on per request | "per 1,000 requests" (ZDR, allowlist, BYOK-without-fallback) | Vercel AI Gateway |
| transaction fee | "% + $0.30 per successful transaction" | Agentic Commerce Protocol (via Stripe) |

## Spot checks against the live pages (2026-12-08, at least 2 per researcher)
| researcher | checked | result |
|---|---|---|
| s1 | Cloudflare DO round-up ("500,000 GB-s ... rounded up to 1,000,000 GB-s", $12.50/million GB-s) | correct |
| s1 | LiveKit "5,000 minutes included (then $0.01 per min)" (livekit.com/pricing.md) | correct |
| s1 | n8n currency | page renders EUR only in server HTML; no USD found. Kept EUR, flagged in compare page |
| s2 | Claude "$10 USD per 1,000 searches", code execution "1,550 free hours ... $0.05 USD per hour, per container" | correct |
| s3 | E2B "$0.000014/s" per vCPU, "$0.0000045/s" per GiB, Pro "$150/month", "$100 (one-time)" | correct |
| s3 | Exa `lite` "$4 / 1k requests", `auto` "$7 / 1k requests" | correct |
| s4 | Pinecone "1 RU for every 1 GB of namespace size, with a minimum of 0.25 RUs", Standard "$50/month" minimum, Builder "$20/month (flat)" | correct |
| s4 | Zep Flex "$125 / month", "50,000 credits included. Then $25 / 10,000 credits", free 10,000 credits | correct |
| s5 | LangSmith per-trace rate: found in the page's calculator code "0.005 LSU / additional trace" and "1 LSU = $1" | correct (not in visible text; page says so) |
| s5 | Temporal "$50 per million Actions", Active $0.042 / Retained $0.00105 per GBh | correct |
| s5 | Langfuse Core "$29 / month", "100k units / month included, additional: $8/100k units" | correct |

## Errors found and fixed in review
1. Trigger.dev S3/S4 (researcher report s5): Pro was given as $50 + ($121.83 − $50) = "$171.83". The correct value is $121.83, because the $50 plan fee includes $50 of usage credit. The product page had no scenario lines. The compare page uses $121.83.
2. LiveKit S1 (livekit-agents page): $0.100 + $0.005 + $0.00123 = $0.106, not "$0.107". Corrected on the page.
3. LlamaCloud S2 (llamaindex page): the page gave marginal prices ($3.00 + $4.50 storage) as the cost. 5,000 credits is under the 10,000 free monthly credits, so the bill is $0. I added a note. S3: added the 3,000 storage credits of a retained 1 GB index, giving $169.50 (the page had $165.00 without storage). The note is on the page; the compare page uses $169.50.
4. Pinecone index size: the researcher used 6.152 GB (S3 $13.84 usage). The compare page uses 6.144 GB (raw float32, no metadata), giving $13.82. Either way the bill is the $50 Standard minimum.
5. Price history: Temporal "not checked" was replaced with a VERIFIED-ARCHIVE change (the 2025-12-10 snapshot shows "Essentials Starting at $100/mo" and "$1,000 in credits"). Inngest got a "probable change, not confirmed" line ("$75/mo" in the 2025-12-05 snapshot; today $99 / $499). E2B, Firecrawl, Exa, Browserbase, Pinecone and Trigger.dev got a note: their closest Dec-2025 snapshot has no server-rendered prices, so no comparison is possible.
6. Scenario judgement calls made in the compare page (no page edit): Agno S3 = $150 (a live deployment needs Pro; the researcher wrote n/a). Pydantic AI / Logfire S3 = $0 and S4 = $174 (Team $49 + 5 × $25 extra seats), assuming 1 record per span (the researcher wrote n/a).
7. Temporal action count: the brief suggested about 2 Actions per activity. The researcher showed from docs.temporal.io/cloud/actions.md that a completed activity is 1 Action (scheduled/retried), so 42 per run. Kept 42.

## UNVERIFIED items (carried on the pages)
- Prices not published or not loadable: Qdrant per-resource rates (calculator only); Restate paid plans; Arize AX overage; Mem0 usage-based overage; n8n overage rate; Langflow hosted rates (no pricing page); LanceDB Enterprise; deepset Enterprise; Mastra extra-project prices; Inngest span-data overage; Dify credits per model call and the plan changes from 2026-12-14; Flowise Cloud shutdown date and overage.
- Units and definitions: Weaviate dimension rate time unit; Zilliz serverless storage rate (dedicated example used); Mastra "connection"; Braintrust bytes per span (S3 uses a 100 KB/span assumption); Vercel AI Gateway free-credit amount; Browserbase max paid session length; E2B paused-sandbox storage fee; Tavily/Brave credit rollover; Agentic Commerce merchant fee beyond Stripe card rates; Genkit/Firebase rates; Playwright MCP snapshot token size.
- Price history: "not checked" on most pages. The clerks could not reach web.archive.org at all. My own run reached it for 8 pages, then got "Connection refused". Most Dec-2025 snapshots of JS-rendered pricing pages contain no prices. Changes found are listed in the compare page (Browser Use, Zep, Temporal, Mem0, LangSmith, Cloudflare, Firecrawl effective date, Dify, Flowise).

## Agents and cost
| agent | model | cap | cost | turns | result |
|---|---|---|---|---|---|
| price-frameworks-tools-s1 (12 L3 hosted-cloud pages) | sonnet | $3.5 | $1.38 | 91 | done, all pages |
| price-frameworks-tools-s2 (16 L3 OSS + 9 L4 pages) | sonnet | $3.5 | $0.83 | 41 | done, all pages |
| price-frameworks-tools-s3 (10 search/browser/sandbox/tool-hub pages) | sonnet | $3.5 | $1.49 | 109 | done, all pages |
| price-frameworks-tools-s4 (9 vector DB/memory pages) | sonnet | $3.5 | $1.79 | 106 | done, all pages |
| price-frameworks-tools-s5 (9 tracing/eval/durable pages) | sonnet | $3.5 | $1.70 | 93 | done, all pages |
| price-frameworks-tools-h1 (15 Wayback URLs) | haiku | $0.8 | $0.02 | 65 | URLs resolve (all 200); CDX unreachable; no diffs |
| price-frameworks-tools-h2 (15 Wayback URLs) | haiku | $0.8 | $0.01 | 50 | same; no diffs |
| researchers + clerks total | | | $7.23 | | |
| area lead (me) | opus | $8 | about $3.4 | | briefs, review, compare page, this report |

## Housekeeping
- Helper scripts I left in pricing/reports/: _pft_check.py (structure check), _pft_grep.py (live-page grep), _pft_wayback.py (snapshot price diff), _pft_hist.py, _pft_scen.py (scenario recompute, writes the compare table), _pft_cov.py. Briefs: pricing/briefs/price-frameworks-tools-s1..s5.md, -h1, -h2 (generated by _pft_slices.py from _pft_common.md).
- Researcher s5 left temporary extracts (pricing/reports/_tmp_*.txt) that it could not delete. They are safe to remove.
- s2 noted that wikilinks inside table cells use an unescaped `|`, the same as elsewhere in the wiki. Renderers that split cells on `|` may break those cells.

## Follow-ups
- Re-run Wayback from a host that web.archive.org does not refuse, using rendered (JS) snapshots where possible. Priority: Inngest (confirm the $75 → $99 plan), Exa, Firecrawl (prices "Effective September 4, 2026"), Browserbase, E2B, Pinecone, Dify (14 Dec change), LiveKit, Mastra.
- Read the Qdrant calculator and Restate's price table in a rendered browser. Get the Weaviate dimension-rate unit and the Zilliz serverless storage and data-transfer rates.
- Measure real token overhead: Playwright MCP snapshot size per page, and MCP tool-definition tokens for a typical 20-tool server. This hidden cost probably exceeds most L5 meters in S3.
- Check whether Flowise Cloud is still sold, and its shutdown date.
- n8n: find out whether a USD price list exists (geo-dependent rendering?).
- The langfuse.md "Limits and gotchas" line says enterprise SSO is a paid cloud feature. The self-host pricing page now lists SSO as included in the OSS edition. This conflicts with the page but is outside the Pricing section, so I did not edit it.
