# Researcher brief: price-apps-s4 (Sonnet) - pricing pass, open-source / local apps and agents (L1)

You are researcher "price-apps-s4" working for area lead "price-apps". Read context/taxonomy.md and
context/page-format.md first (quickly). Your report: pricing/reports/price-apps-s4.md. Your budget is small
(USD 3.5): write each page AS SOON AS it is researched, do not batch to the end.

## Your pages (edit ONLY these files in wiki/ai-stack/products/; nothing else)
aider, anythingllm, cline, goose, hermes-agent, jan, librechat, lm-studio, open-webui, openclaw, opencode
(11 pages; mostly free software - sections can be short, but find every paid edition.)

## Starting URLs (verify; follow links to the real pricing / plan-comparison / docs page)
- aider: https://aider.chat (Apache-2.0; no paid tier; cost = model API) - github repo LICENSE
- AnythingLLM: https://anythingllm.com (desktop free; Cloud / hosted plans pricing page)
- Cline: https://cline.bot/pricing (open-source extension; Teams / Enterprise seats; Cline provider credits)
- goose: https://github.com/block/goose (Apache-2.0)
- Hermes Agent: find the project (Nous Research?) repo + licence; any hosted offering
- Jan: https://jan.ai (AGPL? check), any paid offering
- LibreChat: https://librechat.ai (MIT; any hosted/enterprise offering)
- LM Studio: https://lmstudio.ai (free for home and work? check terms; LM Studio for business / enterprise)
- Open WebUI: https://openwebui.com , licence (it changed to an Open WebUI License with branding clause - quote it), enterprise plan
- OpenClaw: find repo + licence + any hosted offering
- opencode: https://opencode.ai (MIT; OpenCode Zen / Go paid offerings - price them)
For each: licence (quote), paid editions, and one line on the real cost: the model API (link the L7 page) or local
hardware (link the L8/L9 page if obvious). Scenarios S1-S3: "software free; cost = model API tokens (see L7)";
S4 = paid team edition x 10 seats if one exists, else $0 software + API.

## Area focus (what to record)
- Meters here are mostly SEATS and ALLOWANCES: per-seat monthly/annual price (state both and the annual discount),
  minimum seats, what a seat includes (message caps, 5-hour/weekly usage windows, premium-request or credit
  allowances, model access per tier), overage (extra usage at API rates, credit packs, premium-request price), and
  what happens at the cap (hard stop, slower model, pay-as-you-go).
- For every plan ladder (Free / Plus / Pro / Team / Business / Enterprise) record each tier's price and the gates:
  SSO/SCIM, audit logs, data-training opt-out or ZDR, admin controls, higher context, priority access.
- Coding agents: credits, premium requests, agent-minutes, background-agent or cloud-VM charges (e.g. Actions
  minutes), bring-your-own-key mode (then the bill moves to the model API - say so and link the L7 page, e.g.
  [[ai-stack/products/openai-api|OpenAI API]] if that slug exists - check with ls; do not re-document token rates).
- L2 pages are FORMATS: Pricing section = "free format/spec (licence)" plus the plan gate of the product that
  hosts it (which ChatGPT plan may create a custom GPT, which Gemini plan may create Gems) and the hidden cost:
  tokens the definition adds to every request (estimate only if you can quote a size limit, mark CALCULATED).
- "Contact sales" stays "contact sales". Never guess a price. A rate you did not read today is UNVERIFIED.

## Scenarios (per product; answer in your report AND briefly in the page's table only if natural)
S1 = one 10-min agent session, 20 tool calls, 60k in + 8k out. S2 = 1M in (500k uncached + 500k cache-read) +
100k out. S3 = 6,000 S1 sessions in 30 days (360M in + 48M out, 120,000 tool calls; 720 wall-clock hours).
S4 = 10 seats on the cheapest team-capable plan + 10 x (2M in + 200k out)/month + one S3 agent.
For apps: S1-S3 answer "included in plan allowance / consumes N credits or premium requests / n/a (needs API
billing)"; S4 = 10 x seat price (monthly and annual), and whether the usage fits the allowance. Show every
formula and rate; mark CALCULATED.

## Price history
Two Haiku clerks run Wayback checks on the main pricing URLs (reports pricing/reports/price-apps-h1.md and
-h2.md). If those reports exist when you write a page, use them; otherwise run the Wayback "available" curl
yourself for the ONE main pricing URL of each product (timestamp 20251208), compare with today, and write the
result, or write "not checked". Never invent history.

## Deliverables
1. Each page: the "## Pricing" section in the exact format of the shared rules, inserted with Edit immediately
   before "## Sources" (or replacing an existing "## Pricing" section); add your pricing sources to "## Sources".
   Delete nothing else. All six bold lines must be present (write "none found" rather than dropping one).
   Every table row has an evidence label (VERIFIED, VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED).
2. pricing/reports/price-apps-s4.md: per product - pricing URL, evidence quality, S1-S4 with formulas, a meters
   list (meter | vendor's name | product), UNVERIFIED items, follow-ups. Start it early, extend it.
Fetching: WebFetch first; if it fails try `curl -sL -A "Mozilla/5.0" <url>` (one plain command), then the docs
page, then the newest Wayback snapshot (label VERIFIED-ARCHIVE with snapshot date), else UNVERIFIED.
Quote pricing text word for word with URL + access date 2026-12-08.
