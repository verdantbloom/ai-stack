# Area-lead brief: price-apps (Opus) - pricing pass, L0-L2: chat apps, coding agents, subscriptions, seats

You are the area lead "price-apps". The shared rules are prepended above; read context/taxonomy.md and
context/page-format.md first. Your area is exactly these 38 product pages in wiki/ai-stack/products/ (touch no
other product page; five other area leads are editing the rest at the same time):

L1 (33): aider, anythingllm, apple-intelligence, chatgpt, claude-apps, claude-code, cline, copilot-studio,
  cursor, devin, gemini-app, gemini-cli, gemini-enterprise, github-copilot-coding-agent, github-copilot,
  google-jules, goose, grok, hermes-agent, jan, le-chat, librechat, lm-studio, microsoft-365-copilot, open-
  webui, openai-agentkit, openai-codex, openclaw, opencode, perplexity, relevance-ai, servicenow-ai-agents,
  windsurf
L2 (5): agent-skills, agents-md, claude-code-plugins, claude-md-and-rules-files, custom-gpts-and-gems

## What must exist when you stop
1. Every page listed above has a "## Pricing" section in the exact format of the shared rules (inserted before
   "## Sources"; its sources appended to "## Sources"; nothing else on the page deleted). A product with truly
   nothing to price still gets the section with a one-line reason (e.g. "open specification, free, CC-BY-4.0").
2. wiki/ai-stack/compare/pricing-l0-l2.md, written by YOU (not a researcher), with frontmatter `title:` and:
   (a) a METERS table: one row per product - meter name as the vendor calls it | the function it measures |
   headline rate | link to the product page; (b) the SCENARIO table S1-S4 (one row per product the layer allows,
   every cell CALCULATED with the formula and rates shown in a "Workings" section below the table, or "n/a");
   (c) "What the pricing pages don't tell you": the fine print you found (idle billing, minimums, rounding,
   overage, tier gates, expiring credits, rate limits that force an upgrade), each with a quoted source;
   (d) links: [[ai-stack/pricing|Pricing hub]] and [[ai-stack/meters-glossary|Meters glossary]] (the lead writes
   those two pages - do not create them).
3. pricing/reports/price-apps.md: coverage table (product | has Pricing section | evidence quality | pricing URL),
   a METERS LIST for the glossary (meter | vendor's name for it | products), the errors you fixed in review,
   UNVERIFIED items, your agents and their cost, Follow-ups.

## Area focus
- Meters here are mostly SEATS and ALLOWANCES: per-seat monthly/annual price (state both and the annual discount), minimum seats, what a seat includes (message caps, 5-hour/weekly usage windows, premium-request or credit allowances, model access per tier), overage (extra usage at API rates, credit packs, premium-request price), and what happens at the cap (hard stop, slower model, pay-as-you-go).
- For every plan ladder (Free / Plus / Pro / Max / Team / Business / Enterprise) record each tier's price and the gates: SSO/SCIM, audit logs, data-training opt-out or ZDR, admin controls, higher context, priority access.
- Coding agents: credits, premium requests, agent-minutes/ACUs, background-agent or cloud-VM charges, bring-your-own-key mode (then the bill moves to the model API - say so and link the L7 page, do not re-document token rates).
- Open-source apps (Open WebUI, LibreChat, Jan, aider, Cline, goose, opencode, OpenClaw, Hermes ...): licence, then any paid enterprise/cloud/team edition; the real cost is the model API or local hardware - say so in one line.
- L2 pages (agents-md, agent-skills, claude-md-and-rules-files, claude-code-plugins, custom-gpts-and-gems) are FORMATS: Pricing section = "free format/spec (licence)" plus the plan gate of the product that hosts it (e.g. which ChatGPT plan may create a custom GPT) and the hidden cost: tokens the definition adds to every request.
- L0 has no product pages; cover it in the compare page with one paragraph (the surface is priced through the L1 product).
- Scenarios: S4 is the main one (10 seats on the cheapest team-capable plan, and whether 2M in + 200k out per person per month fits the allowance; the shared S3 agent is usually n/a or needs API billing - say which). S1-S3: answer "included in plan allowance / consumes N credits or premium requests / n/a".

## How to run the area (you manage a small team; do not do all the page work yourself)
- Split the product list into slices of about 8-12 products (group by vendor/kind so one researcher reads related
  pricing pages; put fewer products in a slice of heavy pages, more in a slice of free/open-source pages). Write
  one brief per slice to pricing/briefs/price-apps-s<N>.md (writing briefs there is allowed) and start one Sonnet
  researcher per slice, one Bash call each:
  `<workdir>/pricing/spawn.sh sonnet price-apps-s1 briefs/price-apps-s1.md 3.5`
  YOUR QUOTA: at most 4 Sonnet researchers (cap 3.5 each) and at most 2 Haiku clerks (cap 0.8 each):
  `<workdir>/pricing/spawn.sh haiku price-apps-h1 briefs/price-apps-h1.md 0.8`
  The spawn limits are shared by all six areas, so never exceed your quota, and never reuse a name (a used name
  is refused). Names must start with "price-apps-". Never use the Task tool or background agents.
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
- Wait with `<workdir>/pricing/wait.sh price-apps-s1 price-apps-s2 ...` (one Bash call, set the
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
- Your final reply is the text of pricing/reports/price-apps.md.
