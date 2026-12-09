# price-apps-s2 report (2026-12-08)

All 10 pages have a "## Pricing" section inserted before "## Sources" (Sources extended). Nothing else was edited. Haiku clerk reports (price-apps-h1/h2) did not exist, so I ran one Wayback "available" check per main URL myself.

## Per product
| product | pricing URL | evidence quality | price history |
|---|---|---|---|
| claude-apps | https://claude.com/pricing (+ support.claude.com article 11145838) | VERIFIED, page text read in full | VERIFIED-ARCHIVE 2025-12-09 snapshot: Team Standard $25/$30 min 5 -> $20/$25 (2-150 seats); Premium $150 -> $100/$125; Max 5x/20x -> Max 5x $100 + Ultra $200; Pro $17/$20 unchanged |
| claude-code | claude.com/pricing + code.claude.com/docs/en/costs | VERIFIED | same as above |
| gemini-app | https://gemini.google/subscriptions/ | VERIFIED (US) | snapshot 2025-12-11: Ultra $249.99 -> Ultra 5x $99.99 / 20x $199.99; Pro $19.99 unchanged; AI Plus $4.99 new on current page |
| gemini-cli | quota doc in repo + README (geminicli.com/plans not fetched) | VERIFIED but the two project files conflict | free tier and AI Pro/Ultra login moved to Antigravity CLI 2026-06-18 (README) |
| gemini-enterprise | cloud.google.com/gemini-enterprise/pricing is a 404 page; used gemini.google/subscriptions + editions doc | PARTIAL: "Starting at $30" and "$14" only | not checked |
| google-jules | https://jules.google/docs/usage-limits/ | VERIFIED | snapshot 2025-12-05 identical limits table: no change |
| apple-intelligence | no price page; apple.com/apple-intelligence footnotes, support.apple.com/121115 | VERIFIED (statements) | not checked |
| claude-code-plugins / claude-md-and-rules-files / agent-skills | code.claude.com docs, agentskills.io/specification, anthropics/skills README | VERIFIED | n/a |

## Scenarios (CALCULATED)
Rates used are the seat prices on each page; token rates are not repeated here (see L7 API pages).
| | S1 (10 min, 20 tool calls, 60k+8k) | S2 (1M in incl. 500k cached, 100k out) | S3 (6,000 sessions / 30 days) | S4 (10 seats + S3 agent) |
|---|---|---|---|---|
| Claude apps | included in plan allowance; fit unknown (no tokens-per-window published) | n/a (API) | n/a (API; needs [[ai-stack/products/anthropic-api|Anthropic API]]) | 10 x $20 = $200/mo ($2,400/yr) Team Standard annual; 10 x $25 = $250/mo monthly; Premium 10 x $100 = $1,000/mo. Fit of 2M in + 200k out per person: UNVERIFIED |
| Claude Code | included in plan allowance (or API tokens if API key) | n/a | needs API/Enterprise at API rates; 360M in + 48M out, far beyond published per-developer average ($13/active day, $150-250/mo) | same seat sums as above; at vendor average API spend 10 x $150-250 = $1,500-2,500/mo |
| Gemini app | included (compute-based limit) | n/a | n/a | 10 x $19.99 = $199.90/mo (individual Pro; no team plan) |
| Gemini CLI | ~21+ requests of 1,500/2,000 daily cap (assumes 1 request per tool call + 1) | n/a | 200 sessions/day x ~21 = ~4,200 requests/day > 2,000 cap => API/Vertex tokens | UNVERIFIED (Code Assist seat price not read) |
| Gemini Enterprise | n/a | n/a | n/a | 10 x $30 = $300/mo "starting at" |
| Jules | 1 daily task (assumed mapping) | n/a | 200 tasks/day: needs Ultra (300/day, 60 concurrent); seat $99.99 or $199.99/mo | 10 x Pro $19.99 = $199.90/mo (100 tasks/day each) + 1 Ultra seat for S3 |
| Apple Intelligence | n/a | n/a | n/a | n/a ($0 software; hardware-gated) |
| L2 formats | n/a (cost = tokens loaded) | n/a | n/a | n/a |

## Meters list (meter | vendor's name | product)
- seat, individual | Pro / Max / Ultra | claude-apps, claude-code
- seat, team | Standard seat / Premium seat | claude-apps
- seat + usage at API rates, 20-seat minimum | Enterprise | claude-apps, claude-code
- allowance windows | 5-hour session limit, weekly limit, Fable weekly share | claude-apps, claude-code
- overage tokens | usage credits | claude-apps, claude-code
- monthly API credits ($100 Max, $200 Ultra, up to $500 pooled Team) not usable in apps/Claude Code | claude-apps
- seat | Google AI Plus / Pro / Ultra 5x / Ultra 20x | gemini-app
- compute-based usage + AI credits | gemini-app
- seat | Gemini Enterprise "Starting at $30"; Business "$14" | gemini-enterprise
- pooled storage/indexing GiB | gemini-enterprise
- model requests per user per day | Code Assist Standard 1,500 / Enterprise 2,000 | gemini-cli
- tasks per rolling 24h and concurrent tasks | Daily Tasks, Concurrent Tasks | google-jules
- daily usage limit on server-side features | unpublished | apple-intelligence
- metadata tokens (~100 per skill) and body tokens (<5,000) | progressive disclosure | agent-skills
- context tokens per turn | plugin name+description | claude-code-plugins
- context tokens per session | CLAUDE.md under 200 lines, MEMORY.md 200 lines/25KB | claude-md-and-rules-files

## UNVERIFIED items
- Gemini Enterprise Standard vs Plus per-seat prices, Pay-as-you-go and Frontline rates; the pricing page returned a 404 body (a first fetch returned HTTP 404, a later one HTTP 200 with a 404 page). Seat cap conflict: Business "up to 300" (subscriptions page) vs "1-500 users" (editions doc).
- Gemini AI credits price; which plan each of the "$10/$40/$100 monthly credits" rows belongs to.
- Gemini CLI Code Assist Standard/Enterprise seat prices; geminicli.com/plans not read (stale-vs-README conflict flagged on the page).
- Claude: expiry of monthly API credits, ZDR availability, whether S4 token volumes fit a Standard seat allowance, Enterprise self-serve minimum vs contact-sales terms beyond the page's FAQ.
- Jules: which Ultra tier carries "Jules in Ultra"; one task = one session mapping.
- Apple: numeric daily limits, future fee, any charge for ChatGPT via Apple.
- Spec licence of agentskills docs prose; Claude plugin format licence.

## Follow-ups
- Read geminicli.com/plans and developers.google.com/gemini-code-assist/resources/quotas for seat prices.
- Find the real Gemini Enterprise price sheet (Google Cloud SKU page or Workspace pricing) and reconcile with the SECONDARY figures already on the page (Business $21, Standard/Plus $30 vs G-Cloud $25/$35).
- Read support.claude.com articles on usage credits (extra usage price caps, auto-reload) and monthly API credits.
- Antigravity CLI (successor to the Gemini CLI free tier) deserves its own pricing pass.
- Run intermediate Wayback checks (2026-03, 06, 09) for claude.com/pricing and gemini.google/subscriptions to date the Team and Ultra changes.
- Note for editors: gemini-cli page "Limits and gotchas" says free tier no longer applies, consistent with the README; the repo's quota doc is stale.
