# Report: price-frameworks-tools-s3 (L5 search APIs, browsers, sandboxes, tool hub) - 2026-12-08

All 10 pages have a "## Pricing" section (inserted before "## Sources"; new sources appended). Model tokens are excluded from every scenario (billed at L7). All scenario numbers are CALCULATED from the VERIFIED rates quoted below. Region: US list price.

Pages done: brave-search-api, exa, tavily, firecrawl, browser-use, browserbase, playwright-mcp, e2b, daytona, composio. Pages not finished: none.

## Per product

### tavily - https://docs.tavily.com/documentation/api-credits.md
Meters: API credit (Search basic 1, advanced 2; Extract 1 or 2 per 5 URLs; Map 1 or 2 per 10 pages; Crawl = map + extract; Research mini 4-110, pro 15-250 credits per request) | function: web search / page extraction / site map / crawl / research report. 1 credit = $0.008 PAYG; plans $0.0075 to $0.005.
- S1 (20 basic searches): 20 credits x $0.008 = $0.16 (advanced: 40 x $0.008 = $0.32). Inside the 1,000 free credits.
- S2 (2,000 searches basic): 2,000 credits. Free 1,000 + 1,000 x $0.008 = $8.00; or Project plan $30/mo (4,000 credits). Advanced: 4,000 credits = $30 (Project).
- S3 (120,000 searches basic): Growth $500/mo (100,000 credits) + 20,000 x $0.008 = $160 = $660/mo (overage rate assumed to be PAYG, see below). Pure PAYG: 120,000 x $0.008 = $960. Advanced: 240,000 credits = $500 + 140,000 x $0.008 = $1,620.
- S4: no seat price; = S3 ($660 basic).
Fine print: "Pay-as-you-go: $0.008 per credit (allows you to be charged per credit once your plan's credit limit is reached)". Research can use up to 250 credits ($2.00) per call. Rate limits: free 100 req/min; PAYG and Project/Bootstrap/Startup 1,000; Growth 1,500; /research 20 per minute (rate-limits page). Credit expiry/rollover: not stated (UNVERIFIED). Price history: no change vs Wayback 2025-12-09 (VERIFIED); Research credits added later.

### exa - https://exa.ai/pricing , https://exa.ai/docs/reference/pricing.md
Meters: request (`lite` $4/1k, `auto` $7/1k, deep $12-15/1k, answer $5/1k, monitors $2/1k); result above 10 ($1/1k); page per content type (contents $1/1k); AI summary ($1/1k pages); Agent fixed-effort $0.012-$1.00 per run or $0.10 / ACU + $0.005 / search | function: web search, extraction, LLM answer, research.
- S1 (20 searches): lite 20 x $0.004 = $0.08; auto 20 x $0.007 = $0.14.
- S2 (2,000): lite $8.00; auto $14.00. Starter's $10 monthly free credit covers the lite case ($8 < $10).
- S3 (120,000): lite 120 x $4 = $480; auto 120 x $7 = $840. Developer (pay as you go, no minimum) gives 25 QPS, ample (120,000 / 2,592,000 s = 0.05 QPS average). Growth ($1k/mo, billed annually, prepaid) not needed unless Zero Data Retention is required.
- S4: no seats; = S3 ($480 lite).
Fine print: "Your free balance then resets to $10 on the first day of every calendar month. The grant does not accumulate"; out of credits: "requests return 402 Payment Required" (hard cap). ZDR only on Growth (annual prepay $1k/mo = $12,000, CALCULATED) and Enterprise. Requests asking for more than 10 results add $1/1k results. Price history: not checked (Wayback snapshot 20251207213845 exists, fetch failed; the 2026-04 Research API retirement is on the page).

### brave-search-api - https://api-dashboard.search.brave.com/documentation/pricing
Meters: request (Search incl. LLM Context $5.00 / 1,000; Autosuggest and Spellcheck $5.00 / 10,000); query + tokens (Answers $4.00 / 1,000 queries + $5.00 / 1M input + $5.00 / 1M output tokens) | function: web search; LLM-written answer.
- S1: 20 x $0.005 = $0.10 (inside $5 monthly credit).
- S2: 2,000 x $0.005 = $10.00 - $5 free credit = $5.00.
- S3: 120,000 x $0.005 = $600 - $5 = $595. 50 req/s limit is ample.
- S4: no seats = $595.
Fine print: "free $5 in credits every month" (not a rolling or free tier; rollover not stated, UNVERIFIED). Answers capped at 2 req/s. ZDR only on Enterprise ("Contact us"). Price history: not checked (Wayback availability call returned 403).

### firecrawl - https://www.firecrawl.dev/pricing
Meters: credit (Scrape 1/page, Crawl 1/page, Map 1/call (table says 1/page), Search 2 per 10 results, Interact 2 per browser minute, Monitor 1/page/check; JSON/Question/Highlight formats +4 credits/page) | function: page fetch / crawl / search / browser interaction.
- S1: 20 searches x 10 results = 40 credits (inside Free's 1,000). One 10-minute Interact browser session = 10 x 2 = 20 credits. (Per-credit price on top-ups: Hobby $0.005, Standard $0.0025, Growth $0.002, Scale $0.001 - CALCULATED $5 / 1,000, 2,000, 2,500, 5,000.)
- S2: 2,000 searches x 2 credits = 4,000 credits -> Hobby $19/mo ($16 annual), 5,000 credits.
- S3 (search): 120,000 searches x 2 = 240,000 credits. Growth $399/mo (500,000 credits; $333 annual) or Standard $99 + 140,000 x $0.0025 = $350 -> $449; Growth is cheaper. Picked Growth $399/mo.
- S3 (browser): 1,000 h = 60,000 min x 2 = 120,000 credits -> Standard $99 + 20,000 x $0.0025 = $50 -> $149/mo; 24/7 (720 h): 43,200 min x 2 = 86,400 credits -> Standard $99. Concurrency 25 on Standard is enough.
- S4: no seats priced; = S3.
Fine print: "Hobby, Standard and Growth credits do not roll over" (Scale: one month); "A page that responds with an error status such as 403 or 404 ... costs 1 credit"; bought PAYG credits "expire if you cancel your subscription"; ZDR, SSO, SLA Enterprise only; concurrent browsers 2/5/25/50/100. Price history: not checked (Wayback fetch returned a 136-byte error); page says prices "Effective September 4, 2026". The Map row is inconsistent (per page vs per call) - noted on the page.

### browser-use - https://browser-use.com/pricing
Meters: browser hour ($0.06, billed per minute, 1-minute minimum), proxy GB ($5 home-IP, $0.20 direct), model tokens for hosted agents per 1M | function: cloud browser time, traffic, agent LLM.
- S1: 10 min = 10/60 x $0.06 = $0.01 (proxy traffic extra).
- S2: n/a.
- S3: 1,000 h x $0.06 = $60 (+ proxy). 24/7 variant 720 h x $0.06 = $43.20. No subscription; 10 concurrent browsers at $0 paid, enough for the 1.4 average.
- S4: no seats = S3.
Fine print: "US projects created before 13 Nov 2026 keep $0.02/h" - the US rate rose from $0.02 to $0.06 for newer accounts (price history, VERIFIED on live page). "Browsers are cheap. Traffic is the bill." Concurrency unlocks by total paid ($100 -> 50, $1,000 -> 250). "Top-ups never expire." HIPAA BAA and ZDR free self-serve.

### browserbase - https://www.browserbase.com/pricing
Meters: browser hour (Developer $0.12, Startup $0.10, per ms; Large $0.24/$0.20; X-Large $0.48/$0.40), proxy GB ($12 / $10), search call ($5/1k default), fetch call ($1/1k Developer; $0.5/1k Startup; +$4/1k proxies or extract), agent run + tokens | function: cloud browser time, traffic, search, fetch.
- S1: 10 min = 1/6 h x $0.12 = $0.02 (within 100 included hours). 20 searches inside 1,000 included.
- S2: n/a for browsers; 2,000 searches: 1,000 included + 1,000 x $0.005 = $5 on Developer (CALCULATED, $20 plan).
- S3: 1,000 h: Developer $20 + (1,000 - 100) x $0.12 = $128; Startup $99 + (1,000 - 500) x $0.10 = $149. Picked Developer $128. 24/7 720 h: $20 + 620 x $0.12 = $94.40 (Developer). Max paid session length not on the pricing page (UNVERIFIED; Free is 15 minutes/session).
- S4: seats not priced = $128.
Fine print: "no caps or throttling ... billed at your plan's rate"; captcha solving and Large/X-Large only on paid plans; data retention 7/7/30/30+ days; Search 2 RPS and Fetch 5 RPS on all plans; ZDR/HIPAA only Scale/Enterprise. Price history: not checked (Wayback fetch returned compressed binary); Browser Use's page lists Browserbase at $0.12 and $0.10 on the same date (SECONDARY).

### playwright-mcp - https://github.com/microsoft/playwright-mcp
Free, Apache-2.0, no hosted offering. S1-S4: n/a (free software; model tokens billed at L7). Hidden cost: each tool call returns an accessibility snapshot into the model context (`--snapshot-mode` default "full"); `--mobile` "saves tokens". Snapshot token size is not published (UNVERIFIED).

### e2b - https://e2b.dev/pricing , https://docs.e2b.dev/billing.md
Meters: vCPU-second ($0.000014), GiB-second of RAM ($0.0000045; 0.5 GiB = $0.00000225/s), disk free (10 GiB Hobby, 20 GiB Pro); Pro $150/month; SSO $300/mo; +500 concurrency $500/mo | function: sandbox compute while running.
Default size = 2 vCPU + 0.5 GiB = $0.00003025/s = $0.1089/h; 1 vCPU + 2 GiB (used for S1) = $0.000023/s = $0.0828/h.
- S1: 600 s x $0.000023 = $0.0138 (1 vCPU / 2 GiB); default size 600 x $0.00003025 = $0.018.
- S2: n/a.
- S3 (1,000 sandbox-hours = 3,600,000 s): usage 3,600,000 x $0.000023 = $82.80 (1 vCPU / 2 GiB) or $108.90 (default). On Hobby ($0): first month covered by the $100 one-time credit (1 vCPU case), then $82.80/month; Hobby caps: 10 concurrent, 1-hour continuous runtime, 1 sandbox created per second. On Pro: $150 + $82.80 = $232.80 (default size $150 + $108.90 = $258.90, matches the page's own estimator $259). Picked Hobby for 10-minute sessions, Pro if you need >10 concurrent.
- S3 24/7 (720 h one sandbox): 720 x $0.0828 = $59.62 (default $78.41); needs Pro ($150, 24 h max continuous runtime, so pause/resume daily): $209.62 (default $228.41).
- S4: no seats (SSO $300/mo optional add-on) = S3.
Fine print: "You only pay while a sandbox is actively running. Once a sandbox is paused, killed or times out, compute billing stops immediately."; paused retention unlimited; "$100 (one-time)"; Pro "does not grant additional credits"; "If you have no payment method, your workspace is blocked once your credits run out."; some accounts asked for a non-refundable $5 card payment. Paused-sandbox storage fee: none listed (UNVERIFIED that none exists). Price history: not checked (snapshot fetch failed).

### daytona - https://www.daytona.io/pricing , https://www.daytona.io/docs/en/billing.md
Meters: vCPU-hour $0.0504; GiB-hour memory $0.0162; GiB-hour storage $0.000108 (first 5 GiB free); Windows $0.0858/vCPU/h; macOS $0.0082/core/h; GPU per hour (H100 $2.47 preemptible / $4.29 on-demand) | function: reserved sandbox resources. No plan fee.
Size used: 1 vCPU + 2 GiB (Daytona default size not read) = $0.0504 + 2 x $0.0162 = $0.0828/h.
- S1: 1/6 h x $0.0828 = $0.0138.
- S2: n/a.
- S3: 1,000 h x $0.0828 = $82.80; 24/7 720 h = $59.62 (same as E2B's rate at this size). $200 free compute covers the first month. Tier 1 (email verified) pool is 10 vCPU / 10 GiB; Tier 2 needs card + $25 top-up.
- S4: no seats = S3.
Fine print: Stopped and Paused sandboxes "Billed for reserved disk only"; Archived (container sandboxes) "Not billed"; Deleted not billed but snapshots stay billed. Tier gates: Tier 2 $25, Tier 3 $500, Tier 4 "$2000 top-up every 30 days". SSO, audit logs, BYOC Enterprise. Price history: no change in compute rates vs Wayback 2025-12-14 (VERIFIED); GPU/Windows/macOS lists added since.

### composio - https://composio.dev/pricing/platform (developer), https://composio.dev/pricing (For You seats)
Meters: tool call (Pro: 100K/month included, then $0.0003 per call; shared-connection +$0.0003, direct +$0.0001, proxy execute +$0.0002, sandbox +$0.0001), trigger event ($0.003 after 50K), managed-app connection ($0.10 once after 1K), Firewall $0.50 per 1M tokens, add-ons ZDR +$0.0001/call, BAA +$0.0003/call | function: tool execution through Composio.
- S1: 20 calls = 0 (Hobby $0, 100K/month).
- S2: n/a.
- S3: 120,000 calls: Hobby is hard-capped at 100K so cannot run it; Pro $29/mo + (120,000 - 100,000) x $0.0003 = $29 + $6 = $35 (upper bound; the page says Pro has "$29 of included usage credit", which may offset the $6 overage so the bill could be $29 - not confirmed).
- S4: platform has "Unlimited team members" (no seat price) = $35. On the separate seat product, Standard is "$18 per seat / mo." (marked "Coming soon"), 10 seats = $180, CALCULATED, not used.
Fine print: Hobby "hard-capped ... usage pauses until the next month"; "Unused credit expires at the end of each billing month and does not roll over"; API rate limit 2,000 req/min Hobby vs 10,000 Pro; ZDR, BAA, IP allowlist, Firewall billed extra on Pro; trigger events cost 10x a tool call. Price history: not checked (Wayback timed out).

## Meter list (vendor wording | function)
- Tavily: API credit | search / extract / map / crawl / research
- Exa: request, result, page per content type, AI page summary, ACU | search / extra results / content extraction / LLM summary / agent compute
- Brave: request, query, 1M tokens | web+context search / answer
- Firecrawl: credit (page, 10 results, browser minute) | scrape / search / interact
- Browser Use: browser-hour, GB | cloud browser time / proxy traffic
- Browserbase: browser hr (billed per ms), GB of proxies, search calls, fetch calls | browser time / traffic / search / fetch
- E2B: vCPU-second, GiB-second | sandbox compute
- Daytona: vCPU-h, GiB-h memory, GiB-h storage | reserved sandbox resources
- Composio: tool call, trigger event, connection | tool execution

## Summary table (CALCULATED, USD, models excluded)
| product (unit) | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Tavily basic search | $0.16 | $8.00 (free 1,000 + PAYG) | $660 (Growth + PAYG overage) | $660 |
| Exa lite search | $0.08 | $8.00 | $480 | $480 |
| Brave Search | $0.10 | $5.00 after credit | $595 | $595 |
| Firecrawl search | 40 credits (free) | $19 (Hobby) | $399 (Growth) | $399 |
| Firecrawl Interact browser | 20 credits | n/a | $149 (Standard + overage) | $149 |
| Browser Use | $0.01 | n/a | $60 (720 h: $43.20) | $60 |
| Browserbase | $0.02 | n/a | $128 Developer (720 h: $94.40) | $128 |
| E2B 1 vCPU/2 GiB | $0.0138 | n/a | $82.80 Hobby / $232.80 Pro (720 h Pro: $209.62) | same |
| Daytona 1 vCPU/2 GiB | $0.0138 | n/a | $82.80 (720 h: $59.62) | same |
| Composio | $0 | n/a | $35 (Pro) | $35 |
| Playwright MCP | n/a (free) | n/a | n/a | n/a |

## UNVERIFIED / not done
- Price history: only Tavily and Daytona compared to Wayback (Dec 2025). Wayback CDX calls failed from this host (curl exit 7); the availability API worked for most, but several snapshot downloads failed (Exa, Browser Use, E2B, Firecrawl; Browserbase returned compressed binary). Intermediate snapshots (2026-03/06/09) were not checked anywhere.
- Tavily/Exa credit rollover beyond what's quoted; Tavily SSO/ZDR gates; Browserbase max paid session length; E2B paused-sandbox storage fees; Daytona default sandbox size; Composio whether the $29 credit offsets overage; Playwright MCP snapshot token size.
- Tavily marketing page https://tavily.com/#pricing was not read; docs credits page used.

## Follow-ups
- Re-run Wayback for Exa, Browser Use (a rate rise on 2026-11-13 is already recorded), Firecrawl (page says Effective Sept 4, 2026), Browserbase, E2B.
- Read Browserbase's docs billing page for session length caps and proxy/stealth rules; read E2B persistence docs for paused-sandbox storage.
- Measure real Playwright MCP snapshot sizes on 3 typical pages.
