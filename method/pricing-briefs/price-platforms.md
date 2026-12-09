# Area-lead brief: price-platforms (Opus) - pricing pass, L6: managed agent platforms

You are the area lead "price-platforms". The shared rules are prepended above; read context/taxonomy.md and
context/page-format.md first. Your area is exactly these 17 product pages in wiki/ai-stack/products/ (touch no
other product page; five other area leads are editing the rest at the same time):

L6 (17): agentforce, alibaba-cloud-agentrun, azure-ai-foundry-agent-service, bedrock-agentcore, bedrock-
  agents, claude-managed-agents, crewai-amp, databricks-agent-bricks, digitalocean-managed-agents, gemini-
  enterprise-agent-runtime, langgraph-platform, letta-cloud, mistral-agents-api, oci-generative-ai-agents,
  openai-agents-api, snowflake-cortex-agents, watsonx-orchestrate

## What must exist when you stop
1. Every page listed above has a "## Pricing" section in the exact format of the shared rules (inserted before
   "## Sources"; its sources appended to "## Sources"; nothing else on the page deleted). A product with truly
   nothing to price still gets the section with a one-line reason (e.g. "open specification, free, CC-BY-4.0").
2. wiki/ai-stack/compare/pricing-l6.md, written by YOU (not a researcher), with frontmatter `title:` and:
   (a) a METERS table: one row per product - meter name as the vendor calls it | the function it measures |
   headline rate | link to the product page; (b) the SCENARIO table S1-S4 (one row per product the layer allows,
   every cell CALCULATED with the formula and rates shown in a "Workings" section below the table, or "n/a");
   (c) "What the pricing pages don't tell you": the fine print you found (idle billing, minimums, rounding,
   overage, tier gates, expiring credits, rate limits that force an upgrade), each with a quoted source;
   (d) links: [[ai-stack/pricing|Pricing hub]] and [[ai-stack/meters-glossary|Meters glossary]] (the lead writes
   those two pages - do not create them).
3. pricing/reports/price-platforms.md: coverage table (product | has Pricing section | evidence quality | pricing URL),
   a METERS LIST for the glossary (meter | vendor's name for it | products), the errors you fixed in review,
   UNVERIFIED items, your agents and their cost, Follow-ups.

## Area focus
- These bills have SEVERAL meters at once; find every one: runtime (session-hour, vCPU-second / vCPU-hour, GB-second memory, active vs idle time, per-second granularity and minimums), model tokens (included? billed via the L7 API at list price? marked up?), memory (per event stored, per memory record-month, per retrieval), gateway / tool calls (per 1,000 invocations, per search), browser and code-interpreter tools (their own vCPU/GB-hours), identity (per token/credential request), observability (per GB ingested / per span - often billed by another service such as CloudWatch), storage, per-conversation or per-action prices (Agentforce Flex Credits, Copilot-style credits), per-seat licences, deployment-uptime or per-node-executed fees (LangGraph Platform), consumption units (DBU, Snowflake credits, watsonx resource units, OCI per-transaction).
- Say explicitly whether IDLE time is billed (I/O wait, waiting on the model, paused sessions) and what the minimum billable unit is. Quote the sentence.
- Say whether model inference is on the same invoice and at what rate (link the L7 page rather than re-documenting every model's token rates; give the one or two rates you need for the scenarios).
- Scenarios (price BOTH the platform meters and the model tokens, in separate columns, then a total): S1 = one 10-minute session, 20 tool calls, 60k in + 8k out. Assume 1 vCPU and 2 GB when the platform bills resources, and assume the CPU is ACTIVE 20% of the session (2 min) where the platform bills active CPU only - show both the active-only and the wall-clock figure. S3 = 6,000 sessions/month = 1,000 session-hours, 120,000 tool calls, 360M in + 48M out. S2 = tokens only plus any retrieval/knowledge-base meter. S4 = 10 seats where the platform has seats, + 20M in + 2M out, + S3. Use the platform's default/flagship model and name it.

## How to run the area (you manage a small team; do not do all the page work yourself)
- Split the product list into slices of about 8-12 products (group by vendor/kind so one researcher reads related
  pricing pages; put fewer products in a slice of heavy pages, more in a slice of free/open-source pages). Write
  one brief per slice to pricing/briefs/price-platforms-s<N>.md (writing briefs there is allowed) and start one Sonnet
  researcher per slice, one Bash call each:
  `<workdir>/pricing/spawn.sh sonnet price-platforms-s1 briefs/price-platforms-s1.md 3.5`
  YOUR QUOTA: at most 3 Sonnet researchers (cap 3.5 each) and at most 2 Haiku clerks (cap 0.8 each):
  `<workdir>/pricing/spawn.sh haiku price-platforms-h1 briefs/price-platforms-h1.md 0.8`
  The spawn limits are shared by all six areas, so never exceed your quota, and never reuse a name (a used name
  is refused). Names must start with "price-platforms-". Never use the Task tool or background agents.
- Each researcher brief must be self-contained (the shared rules are prepended automatically): the exact list of
  page slugs, the area focus above (copy the relevant bullets), the pricing URLs you already know, the scenario
  definitions adapted to this area, and the deliverables: the "## Pricing" section written into each page with
  the Edit tool, plus pricing/reports/<agent-name>.md listing per product: pricing URL, the scenario numbers
  S1-S4 with formulas, a meters list, and anything UNVERIFIED. Tell them: edit only the listed pages; write each
  page as soon as it is researched (do not batch to the end - the budget can run out); quote word for word; if a
  pricing page will not load with WebFetch, try `curl -sL -A "Mozilla/5.0" <url>`, then the docs page, then the
  newest Wayback snapshot (label it VERIFIED-ARCHIVE with the snapshot date), else UNVERIFIED.
- Haiku clerks do mechanical work only: for a list of pricing URLs you give them, run the Wayback
  available/CDX curl commands from the shared rules (timestamps 20251208, 20260308, 20260608, 20260908), fetch
  the snapshots where the digest changed, and report date | old value -> new value | snapshot URL in
  pricing/reports/<clerk-name>.md; and check that URLs resolve. Start them as soon as you know the pricing URLs
  (they need the URL list in their brief; 10-15 URLs per clerk is realistic). You or the researchers then put
  the result in the "Price history" line of each section; where nothing was found write "no change found
  (Wayback checked <dates>)" or "not checked" - never invent history.
- Wait with `<workdir>/pricing/wait.sh price-platforms-s1 price-platforms-s2 ...` (one Bash call, set the
  Bash timeout to 600000; it waits up to 9 minutes per call and prints DONE or still running - repeat until all
  are DONE). While waiting, research the hardest 2-3 products' fine print yourself and draft the compare page.
- Review: when researchers finish, read every Pricing section in your area. Check with python3 that each page
  has "## Pricing", the six bold lines (Modifiers, Free tier and credits, Tier gates, Limits that act like
  prices, Idle / hidden costs, Price history), a "Checked 2026-12-08" line, and that "## Sources" still exists
  and the page did not shrink (the pre-pass copy of the wiki is in pricing/wiki-before-pricing.tgz; do not
  unpack it into the wiki). Re-fetch and check at least 2 rates per researcher against the live page; recompute
  every scenario number you put in the compare page. Fix errors directly in the pages and list them in your
  report. If a researcher died early (budget), finish its remaining pages yourself, shortest acceptable form first.
- Budget discipline: your own cap is USD 8. Get the researchers started within your first few turns (before deep
  reading), write the compare page skeleton early and extend it, and keep about USD 1.5 for review and the report.

## Conventions
- Wikilinks: [[ai-stack/products/<slug>|Name]]. Rates as `$3.00 / 1M input tokens`, always with the unit.
- Evidence labels exactly: VERIFIED, VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED. Every table row has one.
- Do not copy a rate from memory: a rate you did not read today on a page is UNVERIFIED, even if you are sure.
  Model names and prices change often; trust the live page over what you remember.
- Where the same vendor meter is documented on a page of another area (e.g. token rates on the L7 API page),
  link that page instead of repeating the table; only repeat the one or two rates a scenario needs.
- Scenario constants (everyone uses the same): S1 = 10 min, 20 tool calls, 60k in + 8k out. S2 = 1M in (50% cache
  hits = 500k uncached + 500k cache-read) + 100k out. S3 = 30 days x 200 sessions/day = 6,000 sessions =
  1,000 session-hours, 120,000 tool calls, 360M in + 48M out; "running 24/7" = 720 wall-clock hours where a
  product bills uptime. S4 = 10 seats + 10 x (2M in + 200k out) = 20M in + 2M out, + one S3.
- Your final reply is the text of pricing/reports/price-platforms.md.
