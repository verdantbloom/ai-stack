# price-apps-h2: Wayback price-history check

Clerk: price-apps-h2 (Haiku). Area lead: price-apps. Date of run: 2026-12-08.
Scope: mechanical check only. No wiki page was edited.

## Method and tool notes

- Resolution: `curl -sL -A "Mozilla/5.0" -o /dev/null -w "%{http_code} %{url_effective}"`. Two results came back out of order in the first parallel batch, so cursor and windsurf were re-checked alone. Cursor's pricing URL also returned a plain `308` to `https://grok.com/pricing` in `curl -sI`.
- Snapshots: Wayback availability API (`archive.org/wayback/available`) at 20251208, 20260308, 20260608 and 20260908. The API rate-limited parallel calls (HTTP 429), so the lookups ran sequentially with retries.
- Change lists: the CDX endpoint over `https://web.archive.org` refused connections (exit 7) on every try. The same query over `http://web.archive.org/cdx/...` worked and was used for every URL. The counts below are distinct digests since 2025-12-01 (`collapse=digest`, de-duplicated on the digest value). A digest change is not always a price change: JavaScript builds and timestamps in the HTML also change the digest.
- Price text: WebFetch was not available to this clerk, so each snapshot was fetched with an inline `python3 -I` call. Tags and scripts were stripped, then every `$` amount was extracted with about 70 characters of context. Quotes below are copied from that extraction, so line breaks and some spacing are lost.
- "Newest snapshot": the snapshot nearest 2026-09-08 from the availability API. Later captures exist in the CDX lists (up to late 2026-12), and I did not fetch them.
- No prices were guessed. A snapshot with no extractable dollar figures is marked "snapshot shows no prices".

## Summary table

| # | URL | resolves (code, final URL) | snapshots found (timestamps) | distinct digests since 2025-12-01 (captures) | price changes: date - old -> new - snapshot URL |
|---|---|---|---|---|---|
| 1 | https://cursor.com/pricing | 308 -> 200 `https://grok.com/pricing` (`curl -sI` shows 308 to grok.com/pricing) | 20251209063751, 20260308143002, 20260609063812, 20260908193842 | 422 (495) | 2026-03-08 to 2026-06-09: plan label "Pro" -> "Individual" at $20/mo; Teams $40/user/mo unchanged; Pro+ ($60/mo) and Ultra ($200/mo) not found in the 2026-06-09 and 2026-09-08 extracts (unverified, see detail) |
| 2 | https://windsurf.com/pricing | 200 `https://devin.ai/pricing` | 20251206122336, 20260308150831, 20260527105506 | 45 (45) | between 2026-03-08 and 2026-05-27: Pro $15/month -> $20/month; Teams $30/user/month -> $40/user/month; new Max $200/month tier |
| 3 | https://devin.ai/pricing | 200 `https://devin.ai/pricing` | 20251210150424, 20260322121937, 20260608010836, 20260917101348 | 123 (129) | between 2026-03-22 and 2026-06-08: Core "Pay as you go, starting at $20" ($2.25 per ACU) -> Pro $20/month; Team $500/month -> "$80 /month for team plan + $40/mo per full dev seat"; new Max $200/month tier |
| 4 | https://www.perplexity.ai/pro | 200 `https://www.perplexity.ai/pro` | 20251204070846, 20260302104943, 20260603114644, 20260908173828 | 70 (90) | snapshot shows no prices (20251204070846 and 20260908173828 both 233 characters of text; 20260302104943 and 20260603114644 not fetched) |
| 5 | https://www.perplexity.ai/enterprise/pricing | 200 `https://www.perplexity.ai/hub/pricing?p=enterprise` | 20260106115250, none for 20260308, 20260603114137, 20261023095713 | 28 (45) | between 2026-01-06 and 2026-10-23: "$40 /month per seat or $400/year" and "$325 /month per seat or $3,250/year" no longer in extract; new "Pro ... $17 /month when billed annually" and "Max ... $167 /month when billed annually" |
| 6 | https://grok.com/plans | 200 `https://grok.com/plans` | 20251212152632, 20260320163409, 20260610163744, 20260914111106 | 103 (103) | snapshot shows no prices (20251212152632 and 20260914111106 both about 205-234 characters of text; the other two not fetched) |
| 7 | https://mistral.ai/pricing | 200 `https://mistral.ai/pricing/` | 20251209011005, 20260309011913, 20260610205726, 20260909062153 | 121 (155) | 2025-12-09 "Pro $14.99 Team $24.99" -> 2026-09-09 "Pro $14.99" and "Team $24.99/user/mo" (unchanged); new price points in 2026-09-09 extract ("$10 /mo in API credits", "$15 /mo in API credits", "$30 /mo in API credits", "$50 /mo Users", "Vibe ... $14.99 /mo") |
| 8 | https://relevanceai.com/pricing | 200 `https://relevanceai.com/pricing` | 20251216212107, 20260311122938, 20260616073133, 20260905124017 | 22 (22) | 2025-12-16 prices captured ("$ 19 /month 33% off", "$ 29 /month", "$ 234 /month 33% off", "$ 349 /month"); 2026-09-05 snapshot shows no prices (1552 characters of text) |
| 9 | https://cline.bot/pricing | 200 `https://cline.bot/pricing` | 20251213140726, 20260310205158, 20260611125622, 20260903161143 | 43 (43) | 2025-12-13: "Teams $0/mo* ... *through 2025, then $20/mo/user"; 2026-09-03 snapshot shows no dollar prices (3023 characters of text) |
| 10 | https://anythingllm.com/ | 200 `https://anythingllm.com/` | 20251209022932, 20260307145054, 20260531105243, 20260907155412 | 53 (92) | homepage, not a pricing page. No plan prices in 2025-12-09 or 2026-09-07 snapshots |
| 11 | https://lmstudio.ai/ | 200 `https://lmstudio.ai/` | 20251208183315, 20260309121048, 20260609001736, 20260908173400 | 953 (995) | homepage, not a pricing page. No prices in 20251208183315 or 20260908173400 |
| 12 | https://opencode.ai/ | 200 `https://opencode.ai/` | 20251209070049, 20260308010232, 20260608184046, 20260908202203 | 528 (657) | homepage, not a pricing page. No prices in 20251209070049 or 20260908202203 |
| 13 | https://openwebui.com/ | 200 `https://openwebui.com/` | 20251208024156, 20260310140307, 20260608102825, 20260909193107 | 924 (938) | homepage, not a pricing page. No prices in 20251208024156 or 20260909193107 |

## Detail per URL

Snapshot URLs use the form `http://web.archive.org/web/<timestamp>/<url>`.

**1. cursor.com/pricing.** Snapshot 20251209063751 has "Pro $20 / mo.", "Pro+ $60 / mo.", "Ultra $200 / mo.", "Teams $40 / user / mo.", and "Bugbot Pro $40 / user / mo.". Snapshot 20260308143002 has the same values, so no change there. Snapshot 20260609063812 has "Individual $20 / mo." and "Pro Teams $40 / user / mo." Pro+ and Ultra do not appear in the extract. Snapshot 20260908193842 has "Individual $20 / mo." and "Teams $40 / user / mo." (Pro+ and Ultra again not in the extract). Old -> new: the label "Pro" at $20/mo became "Individual" at $20/mo between 2026-03-08 and 2026-06-09. Whether Pro+ and Ultra were removed or the page layout changed is UNVERIFIED. The Wayback text is partial. Live redirect: cursor.com/pricing returns 308 to grok.com/pricing today (2026-12-08). The date that redirect began was not established.

**2. windsurf.com/pricing.** Snapshot 20251206122336: "Free $0/month 25 credits/mo", "Pro $15/month 500 c[redits]", "Teams $30/user/month 500 credits/user/mo", and "Unlimited +$10/user/mo". Snapshot 20260308150831 matches (Pro $15/month, Teams $30/user/month), so no change yet. Snapshot 20260527105506: "Free $0/month", "Pro $20/month", "Max $200/month", "Teams $40/user/month". Old -> new between 2026-03-08 and 2026-05-27: Pro $15/month -> $20/month; Teams $30/user/month -> $40/user/month; new Max $200/month tier. The 20260608 and 20260908 lookups both returned 20260527105506 as closest, so no later snapshot exists in the availability index. Note: the CDX change list has 45 distinct digests, and the last capture is 20260619065221.

**3. devin.ai/pricing.** Snapshot 20251210150424: "Core Pay as you go, starting at $20", "(at $2.25 per ACU)", "Team $500/month", and "250 ($2.00 per ACU)" on the Teams plan. Snapshot 20260322121937 is the same. Snapshot 20260608010836: "Free $0/month", "Pro $20/month", "Max $200/month", "Team $80/month" with "$40/mo per full dev seat", and "Purchase extra usage at API pricing" for the Max tier. Snapshot 20260917101348 matches 20260608 on these figures. Old -> new between 2026-03-22 and 2026-06-08: Core pay-as-you-go ("starting at $20", $2.25 per ACU) -> Pro $20/month; Team $500/month -> Team $80/month plus $40/mo per full seat; new Max $200/month tier.

**4. perplexity.ai/pro.** Both fetched snapshots (20251204070846, 20260908173828) are JavaScript shells with 233 characters of text and no prices. Snapshot 20260302104943 and 20260603114644 were not fetched. Status: snapshot shows no prices (checked 20251204070846 and 20260908173828).

**5. perplexity.ai/enterprise/pricing.** Snapshot 20260106115250 (closest to 2025-12-08) has "$20 /month or $200/year" (individual tier), "$40 /month per seat or $400/year" (middle tier), and "$325 /month per seat or $3,250/year" (top tier). The availability API found no snapshot for 2026-03-08. Snapshot 20261023095713 has "Individual Enterprise Free ... $0 /month", "Pro ... $17 /month when billed annually", and "Max ... $167 /month when billed annually". The per-seat enterprise figures do not appear in the 2026-10 extract. Old -> new: the per-seat enterprise amounts were not found in the later extract. Whether they were removed or moved is UNVERIFIED (2026-06-03 snapshot 20260603114137 was not fetched). The live URL redirects to `hub/pricing?p=enterprise`.

**6. grok.com/plans.** Snapshots 20251212152632 and 20260914111106 are JavaScript shells (about 205 and 234 characters of text) with no prices. Snapshots 20260320163409 and 20260610163744 were not fetched. Status: snapshot shows no prices (checked 20251212152632 and 20260914111106).

**7. mistral.ai/pricing.** Snapshot 20251209011005: "Free Start today", "Pro $14.99", "Team $24.99", "Enterprise Custom". The student price digits were garbled in extraction. Snapshot 20260909062153: "Pro ... $14.99 /mo", "Team ... $24.99 /user/mo", "$10 /mo in API credits", "$15 /mo in API credits", "$30 /mo in API credits", "$50 /mo Users", a plan "Full access to Vibe ... $14.99 /mo", "Verified students can get Mistral Pro for $5.99 / month (normally $14.99)", and API "Mistral Large costs $0.5 /M tokens in and $1.5 /M tokens out". Pro and Team: no change. New price points (credit amounts and a "$50 /mo Users" line) appear in the 2026-09 extract and were not in the 2025-12 extract. Exact plan names for those new lines are unclear in the extract.

**8. relevanceai.com/pricing.** Snapshot 20251216212107: Free "$ 0 /month", Pro "$ 19 /month 33% off" (annual) and "$ 29 /month" (monthly), Team "$ 234 /month 33% off" and "$ 349 /month", Enterprise custom. Snapshot 20260905124017 has 1552 characters of text and no prices. Status: snapshot shows no prices for 2026-09-05. No change verdict is possible from the late snapshot.

**9. cline.bot/pricing.** Snapshot 20251213140726: "Teams $0/mo* ... *through 2025, then $20/mo/user" and "Open Source Teams (free through 2025, then $20/month after, with first 10 seats always free)". Snapshot 20260903161143 has no dollar amounts. Status: snapshot shows no prices (2026-09-03). No change verdict is possible from the late snapshot.

**10. anythingllm.com.** Homepage only. Snapshot 20251209022932 has no `$` figure. Snapshot 20260907155412 has one match, a statistic ("$0.0M+ Saved by users vs. cloud APIs") that is not a plan price. No pricing page was found on this URL.

**11. lmstudio.ai.** Homepage only. Snapshots 20251208183315 and 20260908173400 have no `$` figures.

**12. opencode.ai.** Homepage only. Snapshots 20251209070049 and 20260908202203 have no `$` figures.

**13. openwebui.com.** Homepage only. Snapshots 20251208024156 (633 characters of text) and 20260909193107 have no `$` figures.

## Notes

- Resolution: 12 of 13 URLs return 200 after redirects. Cursor's pricing URL is a permanent 308 to grok.com; windsurf's resolves to devin.ai. Both are recorded as they are today, not as the old product sites.
- Digest counts are upper bounds on content change, not price changes. The high counts for lmstudio (953), openwebui (924) and opencode (528) are mostly homepage rebuilds.
- CDX endpoint: the documented `https://web.archive.org/cdx/...` form was refused on every try. The `http://` form worked. The http form was used for all counts.
- Rate limits: the availability API returned HTTP 429 on parallel calls. Sequential calls with retries worked.
- Newest snapshot: the nearest 2026-09-08 capture was used. Captures after that (up to late 2026-12) exist in CDX but were not fetched.
- Fetched price text: for every pricing URL, the closest-to-2025-12-08 snapshot and the closest-to-2026-09-08 snapshot were fetched. Extra intermediate snapshots were fetched only where needed to bracket a change: cursor 20260308143002 and 20260609063812; windsurf 20260308150831; devin 20260322121937 and 20260608010836.
- Snapshots listed in the table but not fetched: perplexity pro 20260302104943 and 20260603114644; perplexity enterprise 20260603114137; grok 20260320163409 and 20260610163744; relevanceai 20260311122938 and 20260616073133; cline 20260310205158 and 20260611125622; mistral 20260309011913 and 20260610205726. Changes for those products are bracketed only by the fetched snapshots.
- Hosting: all fetches used public Wayback URLs. No login or sign-up was used.

## Follow-ups

- Confirm cursor Pro+ ($60/mo) and Ultra ($200/mo) status in 2026 Wayback captures (the extract drops them after 2026-03-08; the layout may have changed).
- Find the date cursor.com began redirecting to grok.com (CDX captures of the redirect target).
- Confirm perplexity enterprise per-seat prices ($40 and $325 per seat in the 2026-01 snapshot) against the 2026-06-03 snapshot (20260603114137, not fetched).
- Re-run relevanceai and cline on the 2026-03 and 2026-06 snapshots to find when their price text was removed.
- Run the newest-snapshot comparison against captures after 2026-09-08 (CDX lists run to late 2026-12).
