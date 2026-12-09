# Researcher brief: price-frameworks-tools-s5 (Sonnet) - L5 tracing/eval and durable execution (9 pages)

Your agent name is price-frameworks-tools-s5; your report is pricing/reports/price-frameworks-tools-s5.md.

Your pages: arize-phoenix, braintrust, langfuse, langsmith, promptfoo, inngest, restate, temporal, trigger-dev.

Known pricing URLs (verify): arize-phoenix is open source (Elastic License 2.0 - check) -> Arize AX pricing
https://arize.com/pricing ; https://www.braintrust.dev/pricing ; https://langfuse.com/pricing (units = traces+
observations+scores, overage per 100k units, self-host licence) ; https://www.langchain.com/pricing (LangSmith: per
seat, base traces per 1k, extended-retention traces) ; https://www.promptfoo.dev/pricing (OSS MIT + enterprise) ;
https://www.inngest.com/pricing (executions/steps, concurrency) ; https://restate.dev/pricing (Restate Cloud) ;
https://temporal.io/pricing (Actions per million, Active storage GBh, Retained storage GBh, plan minimums, support) ;
https://trigger.dev/pricing (compute per second by machine size, per-run invocation fee, concurrency).
Capture exactly: what counts as a unit/trace/span/observation/event/action/step/run, retention tiers and their price
difference, seat prices, included volume, overage rate, minimum monthly spend, data ingest GB limits.
Scenarios: S1 = one traced agent session = 1 trace with 41 spans/observations (20 tool + 21 LLM calls) / one workflow
run with 41 steps or Temporal actions (state your action count assumption: e.g. 1 workflow start + 41 activities x
roughly 2 actions) / for Trigger.dev 1 run of 10 minutes on the default machine. S2 = 2,000 traces of 2 spans each
(retrieve + answer) or n/a. S3 = 6,000 traces x 41 spans = 246,000 spans/month; 6,000 workflow runs; Trigger.dev
1,000 compute-hours. S4 = S3 + 10 seats. Include the plan fee needed.


## Area context (from your area lead, price-frameworks-tools)
You are a researcher in the area "price-frameworks-tools" (L3 frameworks, L4 protocols, L5 tools). Read
context/taxonomy.md and context/page-format.md first (quickly). Then work through YOUR PAGES below, one at a time.

### Rules for this job
- Edit ONLY the product pages listed under "Your pages" (wiki/ai-stack/products/<slug>.md). Five other teams edit
  other pages at the same time. Do not create compare pages, the pricing hub or the glossary.
- For each page: Read it, research, then use the Edit tool to insert the "## Pricing" section (exact format from
  the shared rules: Checked line, meter table, and the six bold lines Modifiers / Free tier and credits / Tier gates /
  Limits that act like prices / Idle / hidden costs / Price history) immediately BEFORE "## Sources", and append
  your new sources as extra numbered lines at the end of "## Sources". Delete nothing.
- WRITE EACH PAGE AS SOON AS IT IS RESEARCHED. Do not batch to the end - your budget can run out.
- Quote pricing text word for word (short quotes in the table "rate" cell or in the bold lines) with URL + 2026-12-08.
- If a pricing page will not load with WebFetch: try `curl -sL -A "Mozilla/5.0" <url>` (one plain command, no pipes),
  then the docs/billing page, then the newest Wayback snapshot (`curl -s "https://archive.org/wayback/available?url=<url>"`)
  and label it VERIFIED-ARCHIVE with the snapshot date; otherwise UNVERIFIED. Never write a rate from memory.
- Every table row has an evidence label: VERIFIED, VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED.
- Rates always with the unit, e.g. `$1.00 / 1,000 requests`, `$0.000014 / vCPU-second`.
- Price history: if you have budget, run the Wayback CDX command from the shared rules for the main pricing URL and
  compare the 20251208-ish snapshot with today; otherwise write "not checked" (a clerk may fill it in later). Never invent.
- Wikilinks: [[ai-stack/products/<slug>|Name]].
- Free/open-source: state licence (from the page front matter or the repo LICENSE). Source-available licences:
  quote the commercial-use restriction - it acts like a price.

### Scenarios (model tokens are EXCLUDED - they are billed at L7; say so)
S1 = one 10-minute agent session with 20 tool calls (-> 20 searches / 20 tool calls / one 10-minute sandbox or
browser session at 1 vCPU / 2 GiB unless the product's default differs - say what you used / one trace with about
41 spans (20 tool + 21 LLM calls) / 20 vector queries / 1 workflow run with ~41 steps).
S2 = 2,000 questions, 1 retrieval query each over a 1 GB / 1M-vector (1536-dim) index (for search APIs: 2,000 searches).
S3 = 30 days x 200 sessions/day = 6,000 sessions = 1,000 session-hours, 120,000 tool calls; "running 24/7" = 720
wall-clock hours where a product bills uptime.
S4 = 10 seats + the S3 workload.
Pure frameworks/specs with no hosted offering: S1-S4 = "n/a (free software; model tokens billed at L7)".

### Deliverables
1. The Pricing section on every one of your pages.
2. pricing/reports/<your-agent-name>.md: per product: pricing URL; S1-S4 numbers with formulas and every rate
   (CALCULATED), or n/a; meters list (meter as vendor names it | function measured); fine print worth surfacing
   (idle billing, minimums, rounding, overage, tier gates, expiring credits, rate limits forcing an upgrade) WITH the
   quote and URL; UNVERIFIED items; pages you did not finish. Write the report early (after 3 pages) and extend it.
3. Final reply: the report text.
