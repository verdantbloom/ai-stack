# price-apps-s3 report (pricing pass, L1 apps; checked 2026-12-08)

All 8 pages edited: cursor, windsurf, devin, perplexity, grok, le-chat, relevance-ai, servicenow-ai-agents (Pricing section inserted before Sources, sources added, nothing else deleted).

## Per product
| product | pricing URL | evidence quality | price history |
|---|---|---|---|
| cursor (now Grok Build) | https://grok.com/pricing (cursor.com/pricing 308-redirects there); https://docs.grok.com/build/agents-window/models-and-pricing; .../account/teams/pricing | VERIFIED (plans, pool multiples, third-party rates, token rate). Annual prices not shown; absolute pool size not published | VERIFIED-ARCHIVE 2025-12-09: Pro $20, Pro+ $60, Ultra $200, Teams $40/user. Now Plus $8 / Premium $30 / Super $100 / Ultra $200; Teams seats $30/$100/$200 |
| grok (app) | https://grok.com/pricing | VERIFIED (same X Subscription as Cursor). SuperGrok / Heavy names not found; Grok Business price not read | not checked |
| windsurf (Devin Desktop) | windsurf.com/pricing redirects to https://devin.ai/pricing; docs.devin.ai/desktop/accounts/quota.md | VERIFIED | Wayback fetch failed. Docs: grandfathered Pro $15, Teams $30/seat before Mar 2026; now Pro $20, Teams $80 flat |
| devin | https://devin.ai/pricing; https://docs.devin.ai/admin/billing/self-serve.md | VERIFIED; ACU price = contact sales (Enterprise only) | VERIFIED-ARCHIVE 2025-12-10: Core pay-as-you-go from $20, Team $500/mo with 250 ACUs. Now ACU removed from self-serve |
| perplexity | https://www.perplexity.ai/hub/pricing; help article 11187416 | VERIFIED for Pro/Max annual rates, Enterprise Pro $40/mo or $400/yr, limits. Monthly Pro/Max price, Enterprise Max price, Computer credit $ value UNVERIFIED | not compared (snapshot is JS shell) |
| le-chat (Mistral Vibe) | https://mistral.ai/pricing | VERIFIED; Team "$50 /mo Users" unexplained; absolute caps not published | VERIFIED-ARCHIVE 2025-12-09: Pro $14.99, Team $24.99 - unchanged |
| relevance-ai | https://relevanceai.com/docs/get-started/pricing (public /pricing shows Enterprise only) | VERIFIED | VERIFIED-ARCHIVE 2025-12-16: Pro $19/$29, Team $234/$349 unchanged; Free plan (200 Actions + $2 credits) now retired |
| servicenow-ai-agents | none public (403) | SECONDARY only; contact sales | structure change Apr 2026 (SECONDARY) |

## Scenarios (CALCULATED; every rate from the pages above)
Token rates for "third-party at API list" use Claude Sonnet 5.5 as shown on docs.grok.com: $2 in / $10 out / $0.10 cache read per 1M. Devin docs say extra usage is "billed at API list prices" but give no rate table on the pages I read, so Devin uses the same illustrative Sonnet 5.5 rates (assumption).

**Cursor / Grok Build** (Teams/Premium+ for cloud agents)
- S1: 60k in + 8k out. Sonnet 5.5: 0.06x2 + 0.008x10 = $0.20; + Grok Build Token Rate (68k x $0.25/M = $0.017) on Teams = $0.217. Composer 2.5 (first-party, beyond pool): 0.06x0.5 + 0.008x2.5 = $0.05, no token rate. Inside the weekly pool: no extra charge, pool size unknown.
- S2: Sonnet 5.5: 0.5x2 + 0.5x0.10 + 0.1x10 = $2.05; Teams token rate 1.1M x 0.25 = $0.275 (cache read $0.10 is not "strictly below $0.10") -> $2.325. Composer 2.5: 0.5x0.5 + 0.5x0.2 + 0.1x2.5 = $0.60.
- S3: 360M in + 48M out, uncached: Sonnet 5.5 = 360x2 + 48x10 = $1,200 + token rate 408M x 0.25 = $102 -> $1,302 (tool calls not metered). Composer 2.5: 360x0.5 + 48x2.5 = $300 beyond pool. Needs a Premium seat ($30/mo) for Cloud Agents.
- S4: 10 Premium seats = 10 x $30 = $300/month (annual UNVERIFIED); per-person 2M in + 0.2M out on Composer 2.5 = 2x0.5 + 0.2x2.5 = $1.50, x10 = $15 (fits pool? unknown). Plus S3 agent $300 (Composer) to $1,302 (Sonnet). Total about $615 to $1,617/month. Teams SSO included.

**Grok app**: S1-S3 n/a (app, not an API; agent work is Grok Build above). S4: 10 x Premium $30 = $300/month; annual not shown; whether chat usage fits: pool size unpublished.

**Windsurf / Devin Desktop and Devin**
- S1: inside Pro/Max quota (size unpublished) or on-demand at API list: Sonnet 5.5 illustrative = $0.20 (0.06x2 + 0.008x10); Devin Cloud also counts VM time ("small fraction"), not quantifiable.
- S2: n/a as a product (not a RAG app); token-equivalent $2.05 at the illustrative rates.
- S3: Teams $80/month flat is added to the credit pool; usage $1,200 illustrative (360x2 + 48x10) -> total about $1,200 (subscription $80 is credit, not extra: usage drawn from pool then top-up, so cash outlay = $1,200 if pool exhausted; CALCULATED). Sleep after 5 minutes idle means a 24/7 wall-clock is not billed idle. Concurrency: up to 150 sessions.
- S4: Teams $80 flat for up to 100 members (no per-seat). 10 users x (2M x $2 + 0.2M x $10) = 10 x $6 = $60 illustrative, covered by the $80 credit. + S3 agent $1,200 -> cash roughly $1,200 to $1,260/month depending on credit drawdown. Annual billing not available.

**Perplexity**: S1-S3 n/a (needs API billing; Computer credits meter exists but $/credit UNVERIFIED). S4: 10 x Pro $17 (annual billing) = $170/month ($2,040/yr CALCULATED); Enterprise Pro 10 x $40 = $400/month or 10 x $400 = $4,000/year. Fits allowance: Enterprise Pro 400 Pro Searches/week and 80 Comet queries/month per seat; the token volume is not the meter. Shared hosted agent: n/a.

**Le Chat (Vibe)**: S1-S3 n/a for the app (PAYG credits at API rate exist but rate not on page). S4: 10 x $24.99 = $249.90/month (annual not shown; unexplained "$50 /mo Users" may be a 2-user minimum). Fit: Team caps "fair usage".

**Relevance AI** (Action = one tool run; Vendor Credit = LLM/tool cost)
- S1: 20 Actions. Plan-included on Pro (2,500/month = 125 such sessions). Extra: 20 x $0.08 = $1.60. LLM cost: Vendor Credits at wholesale (model rate not on page) or BYOK.
- S2: no tool calls; Actions n/a; LLM cost via Vendor Credits ($20 per 10,000 = $0.002/credit, but credits per token not published) or BYOK -> UNVERIFIED.
- S3: 6,000 x 20 = 120,000 Actions. Team includes 7,000; extra 113,000 = 113 x $80 = $9,040; + Team $349 (monthly) or $234 (annual) -> $9,389 monthly-billed / $9,274 annual-billed. LLM cost separate (credits or BYOK).
- S4: one Team org covers 10 users (5 build + 45 end users): $349/month; the 10 people's chat usage mostly Vendor Credits ($70 included = 35,000 credits); the shared agent adds the S3 Actions: $349 + $9,040 = $9,389/month (Actions only).

**ServiceNow AI Agents**: S1-S4 n/a / contact sales (assist-based consumption, no public rate).

## Meters list
| meter | vendor's name | product |
|---|---|---|
| Weekly token pool shared across surfaces (multiple of Plus) | "usage", "weekly pool" | cursor, grok |
| Token at third-party list price from prepaid credit | "third-party usage", prepaid credit | cursor |
| Per-million tokens surcharge on third-party | "Grok Build Token Rate" ($0.25/M) | cursor (Teams/Enterprise, also BYOK) |
| Daily + weekly token quota; on-demand credits at API list | "quota", "on-demand credits", "extra usage" | devin, windsurf |
| Agent effort unit (Enterprise) | ACU | devin, windsurf (Enterprise) |
| Prompt credit per premium-model message (legacy) | credit ($120/1000) | windsurf (legacy enterprise) |
| Tool run | Action ($80 per 1,000 extra) | relevance-ai |
| LLM + tool pass-through cost | Vendor Credit ($20 per 10,000) | relevance-ai |
| Search/Research/Comet/file creation per week or month | limits ("average use" / "advanced use") | perplexity |
| Computer agent work | credits (4,000 / 35,000 bonus; 10,000 monthly on Max) | perplexity |
| Messages, web searches, images per day / fair usage; PAYG credits at API rate | "fair usage limits", PAYG credits | le-chat |
| Generative-AI interaction or agent task | assist | servicenow-ai-agents |

## UNVERIFIED items
- Cursor/Grok: annual prices; absolute weekly pool size; Bugbot current add-on price; Cloud Agent VM charge; BYOK on individual plans; Grok Business price; "SuperGrok" mapping.
- Devin/Windsurf: quota sizes; $ per ACU (Enterprise: contact sales); Windsurf Dec-2025 snapshot not read (fetch failed); model rate table (docs.devin.ai/desktop/models.md) not read.
- Perplexity: monthly Pro/Max price, Enterprise Max price, Computer credit $ value and per-task consumption, individual-plan numeric limits.
- Le Chat: meaning of "$50 /mo Users"; PAYG credit rate; absolute caps; annual price.
- Relevance AI: credits-per-token conversion.
- ServiceNow: all prices; every figure is SECONDARY.

## Follow-ups
- Read https://docs.devin.ai/desktop/models.md and get the per-model rate table to replace the illustrative Sonnet 5.5 rate.
- Cursor: read https://docs.grok.com/build/agents-window/bugbot (current Bugbot price) and cloud-agents page for VM charges; check annual billing on grok.com/pricing with a browser-capable fetch.
- Perplexity: browser-render https://www.perplexity.ai/hub/pricing for the monthly toggle and the Enterprise tab; find the Computer credits help article.
- Relevance AI: "Plans and credits" in-platform page for credits-per-model.
- ServiceNow: browser-based fetch of Now Assist/AI agents pricing, or the 2025-11-28 Wayback snapshot; keep "contact sales".
- Intermediate Wayback snapshots (20260308, 20260608, 20260908) were not checked for any product; the h1/h2 clerk reports did not exist when pages were written.
- Page-quality notes: the existing cursor page header says docs.grok.com is current and cursor.com docs redirect there - that is why the brief's docs link is the grok.com one.
