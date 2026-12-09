# Report: area-protocols-tools-s2 (L5 sandboxes, browsers, web search/crawl)

Date: 2026-12-08. Eight product pages written in wiki/ai-stack/products/: e2b, daytona, browserbase, playwright-mcp, browser-use, firecrawl, tavily, exa. All are layer L5, with the Capabilities table, Limits, Run-locally and Sources sections from page-format.md. Page length was not word-counted; the pages are close to the 350-700 word range, but some tables may push a page over.

## Material findings (name, owner, status changes)
- **E2B**: self-host repo `e2b-dev/infra` now redirects to `e2b-dev/runtime` (Apache-2.0, Firecracker, Go). The official `e2b-dev/mcp-server` is marked Deprecated; MCP is now a gateway inside sandboxes (200+ servers from the Docker MCP Catalog). Multi-node self-host is an Enterprise offering; the open Embed package is single-node.
- **Daytona**: README says that as of June 2026 core development moved to a private codebase and the public repo (AGPL-3.0) is unmaintained (frozen at v0.190.0). Default sandbox is a Linux container; VM, GPU, Windows and macOS sandboxes also exist. The container runtime is not named in the pages read.
- **Browserbase**: now describes itself as a "browser agent platform" (browsers, search, fetch, functions, model gateway, identity). The MCP repo is archived; the hosted MCP is `mcp.browserbase.com/mcp`. Max session 6 h; Free 15 min.
- **Playwright MCP**: Apache-2.0, release v0.0.86; the README steers coding agents to a separate Playwright CLI + skills for token efficiency. Role chosen: supporting-service (local server process).
- **Browser Use**: library 1.0.x (MIT) rewritten around a REPL over CDP on Pydantic AI; Cloud API V4. Tagged also_layers L3 because it contains its own agent loop; L5 kept as primary. Role: library.
- **Firecrawl**: AGPL-3.0 server, MIT SDKs and MCP server; new "Firecrawl Local" Rust binary; Interact, Agent, Alexandria are cloud-only.
- **Tavily**: acquired by Nebius (announced 2026-02-10; completion SECONDARY). Tavily's own docs say it is part of the Nebius portfolio. Vendor slug on the page is `nebius`.
- **Exa**: Research API retired 2026-04-01 (HTTP 410); `findSimilar` and `/context` deprecated.

## Sources that failed / not read
- GitHub API `GET /repos/daytonaio/daytona/license` returned 404; licence was confirmed from the LICENSE file at tag v0.190.0 instead.
- Nebius newsroom announcement: HTTP 200, body not read; the acquisition date and price come from a WebSearch result summary (SECONDARY). The price is not stated by Nebius.
- Daytona sandbox-management doc (15-minute auto-stop default) only seen via search snippet: SECONDARY. The 104 KB sandboxes page was fetched but not fully read.
- Not read: Daytona billing/pricing, E2B per-second compute rates, Browserbase isolation internals, Firecrawl credit prices, Tavily/Exa terms of service, tavily-python/exa-py SDK licences.
- No fetch failed outright.

## Gaps
- Isolation technology for Browserbase, Browser Use Cloud, Tavily and Exa: unknown (not documented in pages read).
- Exa's retrieval method (neural/embedding): not stated in the pages read.
- Self-host parity with the cloud for E2B and Daytona: unknown.
- Firecrawl self-host: whether Interact/Agent are in the full server, and anti-bot parity: unknown.

## Notes
- Two fetched pages (Browser Use README, Firecrawl README) contained text addressed to AI agents (send feedback to vendor API; fetch an onboarding skill). Neither was acted on; noted on the pages as vendor content.
- The session was non-interactive; the Claude Docs MCP tools offered mid-session were not used.

## Follow-ups
- Read Daytona's current docs (billing, isolation, self-host) and github.com/daytona to see what remains open source after June 2026.
- Add a layer comparison for L5 sandboxes (E2B, Daytona, Modal) and one for web search/crawl (Tavily, Exa, Firecrawl, Brave Search API), only within each kind.
- Check Stagehand as its own page (Browserbase relation) and the Docker MCP Catalog.
- Re-verify Tavily post-acquisition terms and Nebius's own announcement text.
