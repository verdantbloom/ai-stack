# Shared rules (every agent) - PRICING PASS on the AI stack wiki

Project: add the fine print of vendor pricing to the AI stack wiki (https://wiki.verdantbloom.bar/ai-stack/).
Working dir: <workdir>. The wiki source is wiki/ai-stack/ (220 product pages, 17 layer
pages, compare/ and vendors/). Read context/taxonomy.md and context/page-format.md first. Today is 2026-12-08.
Your run's files (briefs, reports) live in pricing/. Write reports to pricing/reports/<your-name>.md.

Key idea: a pricing page SELLS FEATURES but METERS FUNCTIONS. For every product, record what is actually counted
(the meter), which function it measures, and every rule that changes the bill.

- Do the work yourself. Only agents whose brief says so may start agents, and only via pricing/spawn.sh
  (absolute path <workdir>/pricing/spawn.sh). Never use the Task tool or background agents.
- One plain command per Bash call (no `;`, `&&`, pipes or `2>&1`). For a long wait, set the Bash timeout to 600000.
- Write only inside wiki/ai-stack/ and pricing/reports/.
- Evidence: quote pricing text WORD FOR WORD with URL + access date. Labels: VERIFIED (read on the vendor's own
  pricing/docs page today), SECONDARY (third party), CALCULATED (your arithmetic from VERIFIED numbers, show the
  formula), UNVERIFIED (could not load). "Contact sales" stays "contact sales"; never guess a price.
  Free/open-source software: say so with the licence, then price its hosted/managed offering if one exists.
- Currency USD; state the region if prices vary by region (default us-east / US list price).
- Never delete existing page content. Add or replace only the "## Pricing" section on product pages
  (insert it before "## Sources" if there is no Pricing section; add your sources to "## Sources").
- No secrets, no logins, no private details. Public pages only. Do not sign up for anything.
- Write early and extend. Stop when your brief's acceptance is met; ideas go under "Follow-ups" in your report.
- If a Write is refused, put the full report in your final reply. Your final reply: the report text.

## The "## Pricing" section on each product page
```
## Pricing
Checked 2026-12-08 · pricing page: <url>
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
| ... |
**Modifiers:** batch / cache read+write / long-context / priority / region / spot vs on-demand (each with rate)
**Free tier and credits:** ... (limits, expiry)
**Tier gates:** features only on higher plans (ZDR, SSO, audit logs, private networking, higher rate limits)
**Limits that act like prices:** rate limits per tier, quotas, hard caps vs overage
**Idle / hidden costs:** idle billing, storage, egress, per-tool-call or per-search fees
**Price history (last 12 months):** date | change | source (Wayback snapshot URL) - or "no change found"
```
Wayback: `curl -s "https://archive.org/wayback/available?url=<pricing-url>&timestamp=20251208"` gives the
closest snapshot; also try timestamps 20260308, 20260608, 20260908. CDX list:
`curl -s "https://web.archive.org/cdx/search/cdx?url=<pricing-url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"`
(distinct digests = the page changed).

## Worked scenarios (used on compare/pricing-*.md pages; price each product that the layer allows)
- S1 Agent session: one 10-minute agent session, 20 tool calls, 60k input + 8k output tokens total.
- S2 RAG answers: 1M input tokens + 100k output tokens of question answering over documents, 50% cache hits.
- S3 Always-on agent: one agent running 24/7 for 30 days, 200 sessions/day of S1 size.
- S4 Small team: a 10-person team, each person using a chat app + coding agent daily for a month
  (about 2M input + 200k output tokens per person per month), plus one shared hosted agent at S3 size.
Show the formula and every rate used; mark results CALCULATED. If a product cannot run a scenario, write "n/a".
