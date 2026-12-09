# price-apps-h1: Wayback price-history check

Clerk: price-apps-h1 (Haiku). Scope: mechanical check only; no wiki pages edited. Access date: 2026-12-08.

Method: `curl` to each live URL (status and final URL); `archive.org/wayback/available` for the closest snapshot to 20251208, 20260308, 20260608 and 20260908; `web.archive.org/cdx` for captures since 2025-12-01. Snapshot text was read with curl and searched for `$` prices, because WebFetch is not available in this session. The brief's `awk` digest count was held for approval, so distinct-digest counts are NOT computed (see notes).

## Summary table

| # | URL | resolves (code, final URL) | snapshots found (timestamps) | distinct digests since 2025-12-01 | price changes: date - old -> new - snapshot URL |
|---|---|---|---|---|---|
| 1 | https://chatgpt.com/pricing | 200, https://chatgpt.com/pricing/ | 20251209175655, 20260309103130, 20260609015824, 20260908194256 | not computed; ~977 CDX rows | Not determined. Dec-2025 and 2026 snapshots load plan prices from templates (`{prices.chatgpt.team.monthly.2026}`), so no resolved numbers. Only resolved text found: Business "$20 per month per user for the annual plan and $24 per month per user for the monthly plan" (20251209175655, http://web.archive.org/web/20251209175655/https://chatgpt.com/pricing) |
| 2 | https://developers.openai.com/codex/pricing | 200, https://learn.chatgpt.com/docs/pricing (redirect) | 20251209182848, 20260307184639, 20260609144552, 20260708070312 | not computed; ~80 CDX rows | pending (snapshot text not fetched) |
| 3 | https://openai.com/api/pricing/ | 200, https://openai.com/business/pricing/#api (redirect) | 20251211143911, 20260308192816, 20260610055412, 20260909122111 | not computed; ~150 CDX rows | see detail below |
| 4 | https://github.com/features/copilot/plans | 200, https://github.com/features/copilot/plans | 20251208203508, 20260309152349, 20260609081255, 20260908234456 | not computed; 2167 CDX rows | see detail below |
| 5 | https://docs.github.com/en/copilot/get-started/plans | 200, https://docs.github.com/en/copilot/get-started/plans | 20251208000221, 20260308143838, 20260610003924, 20260909230549 | not computed; ~150 CDX rows (newest 20261208025516) | pending (snapshot text not fetched) |
| 6 | https://www.microsoft.com/en-us/microsoft-365/copilot/pricing | 403 to curl (final URL unchanged) | 20250816015003 returned for all four timestamps | 1 CDX row: 20260107045742 | pending (snapshot text not fetched) |
| 7 | https://www.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-studio | 403 to curl (final URL unchanged) | 20250820100725 returned for all four timestamps | CDX call failed (exit 7); not retried | pending (snapshot text not fetched) |
| 8 | https://claude.com/pricing | 200, https://claude.com/pricing | 20251209003345, 20260309014545, 20260608211126, 20260909053101 | CDX call failed (429); not retried | see detail below |
| 9 | https://gemini.google/subscriptions/ | 200, https://gemini.google/subscriptions/ | 20251211011132 (for 20251208); 20260308 timed out; 20260608 and 20260908 returned 429 | CDX saved to tool-results; not counted | pending (snapshot text not fetched) |
| 10 | https://cloud.google.com/gemini-enterprise/pricing | 200, https://cloud.google.com/gemini-enterprise/pricing | 20261121004203 returned for both 20251208 and 20260908 (no earlier capture found) | not run | Snapshot 20261121004203 shows no prices (page has no `$` price strings) |
| 11 | https://jules.google/ | 200, https://jules.google/ | 20251210232628 (for 20251208); 20260909060649 (for 20260908) | not run | pending (snapshot text not fetched) |
| 12 | https://one.google.com/about/plans | 200, https://one.google.com/about/plans | 20251208200506 (for 20251208); 20260909124831 (for 20260908) | not run | see detail below |

Timestamps 20260308 and 20260608 were queried for every URL. The table lists the distinct snapshot results for each URL.

## Price changes found (detail)

**#8 claude.com/pricing** (only URL where a before/after comparison was fully read)
- 2025-12-09 snapshot (http://web.archive.org/web/20251209003345/https://claude.com/pricing): Pro annual "$17"; Pro monthly "$20 if billed monthly"; Max "From $100"; Team standard "$25" per person/month with annual discount, "$30 if billed monthly", minimum 5 members; Team premium seat "$150". Web search "$10 / 1K searches"; code execution "$0.05 per hour per container".
- 2026-09-09 snapshot (http://web.archive.org/web/20260909053101/https://claude.com/pricing): Pro annual "$17" ("$200 billed up front"); Pro monthly "$20"; Max "From $100"; Team standard annual "$20" per seat per month, monthly "$25"; Team premium annual "$100", monthly "$125". API rate card shows per-MTok prices (for example "$10 / MTok" and "$50 / MTok" in one tier, "$0.25 / MTok"). Tools: "$10 / 1K searches", "$0.05 per hour per container", "$0.08 per session-hour for active runtime".
- Changes: Team standard seat $25 -> $20 per month (annual billing), $30 -> $25 (monthly). Team premium seat $150 -> $100 (annual). Pro and Max: no change found.
- Caveat: the Dec-2025 snapshot showed no per-MTok API rate card in the text read; it is not known whether the API rates changed. Sources: both snapshot URLs above.

**#4 github.com/features/copilot/plans**
- 2025-12-08 snapshot (http://web.archive.org/web/20251208203508/https://github.com/features/copilot/plans): text contains "$19 per user per month" and "$39 per user per month", "$10" and "$39" plan blocks, "Pro: $15 monthly total credits", "$100 per month", "$200 per month", and "1 AI credit = $0.01 USD".
- 2026-09-08 snapshot (http://web.archive.org/web/20260908234456/https://github.com/features/copilot/plans): "$10 per month", "$39 per month", "per month or $100 per year", "per month or $390 per year", "Purchase additional premium requests at $0.04/request".
- Mapping of the two snapshots was not reconciled plan by plan (the Dec page is a JSON-heavy build and the plan names differ between the two captures). Not confirmed as a change; treat as UNVERIFIED until the plan labels are matched.

**#3 openai.com/api/pricing/**
- 2025-12-11 snapshot (http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/): model rows with "Input: $1.250 / 1M tokens", "Cached input: $0.125 / 1M tokens", "Output: $10.000 / 1M tokens"; a row "$0.250 / 1M" input, "$2.000" output; a row "$0.050 / 1M" input, "$0.400" output; "$15.00 / 1M" input, "$120.00" output; "$3.00 / 1M" input, "$0.75" cached, "$12.00" output; fine-tune "Training: $25.00 / 1M tokens"; "$0.80 / 1M" input, "$3.20" output; "$4.00 / 1M" input, "$1.00" cached.
- 2026-09-09 snapshot (http://web.archive.org/web/20260909122111/https://openai.com/api/pricing/): text read contained plan lines such as "$20/month if billed annually. $25/month if billed monthly" and "$100/month if billed annually. $125/month if billed monthly". The per-1M API rows were not found in the same grep. Not matched row by row, so no change is confirmed for API token prices. Status: UNVERIFIED.

**#12 one.google.com/about/plans**
- 2025-12-08 snapshot (http://web.archive.org/web/20251208200506/https://one.google.com/about/plans): grep for `$` found no price strings (JS-rendered). Snapshot shows no prices for this date.
- 2026-09-09 snapshot (http://web.archive.org/web/20260909124831/https://one.google.com/about/plans): "$1.99/mo" (100 GB), "$9.99/mo" (2 TB), "$19.99/mo" (5 TB, AI Pro label), "$19.99 / year (save $3.89)" for 100 GB annual. Comparison with Dec 2025 not possible because Dec shows no prices.
- Change: none can be confirmed; the earlier snapshot shows no prices.

**#1 chatgpt.com/pricing**
- No change confirmed. Both 2025 and 2026 snapshots render plan prices as templates; the live page (curl, 200) exposes only one literal dollar string ("Pro $100" in a navigation label).

## Snapshot coverage gaps

- #2, #5, #6, #7, #9, #10 (text), #11: snapshots located but price text not extracted (time and rate limits). Next step: fetch the 20251208-closest and 2026-09 snapshots listed above.
- The Wayback availability endpoint returned the same single capture for all four timestamps for Microsoft (#6, #7) and Gemini Enterprise (#10). Those results reflect the archive, not a change.

## Notes

- Microsoft pages (#6, #7) return 403 to curl with a Mozilla user agent. They could not be read from this sandbox. The CDX for #6 shows one row (20260107045742) since 2025-12-01, and the same digest appears in the ChatGPT CDX (20261208003428), which suggests a stub or error page rather than a real capture. Not verified.
- Distinct-digest counts were NOT computed. The brief's `awk` counting was held for approval in this session, and no other tool was approved for that. Row counts from the CDX output are approximate and include repeats. `collapse=digest` only merges adjacent duplicates.
- Wayback access was intermittent: exit code 7 on many calls and HTTP 429 from archive.org at times. Several calls were retried after waits. Rows marked "not run" or "CDX call failed" were not retried after the final rate limit.
- Snapshot timestamps requested as 2026-03-08, 2026-06-08 and 2026-09-08 are all in the past relative to 2026-12-08, so they were included as the brief asked.
- Dates in this report are the access date (2026-12-08) unless a snapshot timestamp is given.

## Follow-ups

- Finish snapshot text reads for #2, #5, #6, #7, #9, #11 and the Dec-2025 text for #10 and #12.
- Compute distinct digests with awk or another approved method for #1 to #5 and #9 (CDX files are saved under the tool-results directory).
- Match plan names for #4 (GitHub) and #3 (OpenAI Sep 2026) before calling any change.
