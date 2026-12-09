# Researcher brief: price-frameworks-tools-s4 (Sonnet) - L5 vector databases and memory stores (9 pages)

Your agent name is price-frameworks-tools-s4; your report is pricing/reports/price-frameworks-tools-s4.md.

Your pages: chroma, lancedb, milvus, pgvector, pinecone, qdrant, weaviate, mem0, zep.

Known pricing URLs (verify): https://www.trychroma.com/pricing (Chroma Cloud) ; https://lancedb.com/pricing (LanceDB
Cloud/Enterprise) ; milvus is Apache-2.0 -> Zilliz Cloud https://zilliz.com/pricing (CU-hours, serverless vCUs,
storage) ; pgvector is PostgreSQL-licensed free extension -> note hosted Postgres costs belong to the DB host, give one
example only if a vendor page states it, else "priced by the Postgres host" ; https://www.pinecone.io/pricing (read
units, write units, storage GB-month, minimum monthly spend per plan) ; https://qdrant.tech/pricing (free 1GB cluster,
hourly per resource; hybrid/private) ; https://weaviate.io/pricing (serverless per dimensions stored / Flex/Plus
plans, minimums) ; https://mem0.ai/pricing (plans, memories added, retrieval API calls) ; https://www.getzep.com/pricing
(credits / episodes).
Capture exactly: read unit and write unit definitions (how many RUs a query of top_k on 1M vectors costs if the docs
say so), storage per GB-month, dimension-based pricing, minimum monthly spend / commitment, free tier limits and
inactivity pausing/deletion of free clusters, backups, egress, region multipliers.
Scenarios: S1 = 20 vector queries (+ upserting nothing). S2 = 2,000 queries over a 1M-vector 1536-dim index (~6.1 GB
raw float32: 1,000,000 x 1536 x 4 bytes = 6.144 GB; the brief's '1 GB' refers to source text - state the storage size
you used and why) for one month of storage + the queries. S3 = 120,000 queries/month on the same index (memory stores:
120,000 memory retrievals + 6,000 memory adds). S4 = S3 + 10 seats if seats are priced. Include plan minimums.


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
