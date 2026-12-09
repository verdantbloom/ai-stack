# price-frameworks-tools-h2 — Wayback price history (mechanical check)

Checked 2026-12-08. Scope: mechanical Wayback check only. No wiki pages edited. No prices researched.

## Access problems (affect every row)

- `https://web.archive.org/cdx/search/cdx?...` (the CDX list, needed for distinct-digest counts) failed with curl exit 7 (could not connect) for every URL except langfuse, whose CDX call returned an empty body.
- `https://web.archive.org/web/<timestamp>/<url>` (snapshot fetch) is not reachable from this sandbox. A `curl -sI https://web.archive.org/` attempt also failed with exit 7. Snapshot bodies could not be loaded, so **no price comparison was possible for any URL**.
- `https://archive.org/wayback/available?...` works and returns the closest snapshot. It was used to get snapshot URLs and timestamps. It does not give distinct-digest counts.
- Langfuse availability returned `403 upstream_error`. Zep and Temporal (2025-12-08 lookup) returned `429 Too Many Requests`. I did not retry these.
- Per the brief's budget rule (more than 3 tool calls means "partial"), every URL is marked **partial**.

## Results

| url | http status | snapshots since 2025-12-01 (count of distinct digests) | date | old value -> new value | snapshot URLs |
|---|---|---|---|---|---|
| https://langfuse.com/pricing | 200 | 0 by CDX (CDX body empty). Availability API: 403 upstream error, so inconclusive. **partial** | — | no snapshots (CDX empty; availability inconclusive) | none |
| https://www.langchain.com/pricing | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-01 | not compared (snapshot body unreachable) | http://web.archive.org/web/20251201221402/https://www.langchain.com/pricing |
| https://www.braintrust.dev/pricing | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-03 | not compared (snapshot body unreachable) | http://web.archive.org/web/20251203104028/https://www.braintrust.dev/pricing |
| https://arize.com/pricing/ | 200 | not retrieved (CDX unreachable). Closest to 2025-12-08 is 2025-11-24, outside the window; no in-window snapshot found by availability. **partial** | 2025-11-24 (outside window) | not compared | http://web.archive.org/web/20251124022006/https://arize.com/pricing/ |
| https://temporal.io/pricing | 200 | not retrieved (CDX unreachable). Availability for 2025-12-08 returned 429, not retried. Closest to 2026-03-08 is 2026-03-06. **partial** | 2026-03-06 (2025-12-08 lookup rate-limited) | not compared | http://web.archive.org/web/20260306005204/https://temporal.io/pricing |
| https://www.inngest.com/pricing | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-05 | not compared | http://web.archive.org/web/20251205053732/https://www.inngest.com/pricing |
| https://trigger.dev/pricing | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-09 | not compared | http://web.archive.org/web/20251209111736/https://trigger.dev/pricing |
| https://restate.dev/pricing | 200 | not retrieved (CDX unreachable). Closest snapshot is on www.restate.dev, 2026-07-10. **partial** | 2026-07-10 (closest to 2025-12-08) | not compared | http://web.archive.org/web/20260710033742/https://www.restate.dev/pricing |
| https://n8n.io/pricing/ | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-09 | not compared | http://web.archive.org/web/20251209063404/https://n8n.io/pricing/ |
| https://dify.ai/pricing | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-15 | not compared | http://web.archive.org/web/20251215205359/https://dify.ai/pricing |
| https://livekit.io/pricing | 200 (redirects to https://livekit.com/pricing) | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-10 | not compared | http://web.archive.org/web/20251210085340/https://livekit.io/pricing |
| https://www.llamaindex.ai/pricing | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-09 | not compared | http://web.archive.org/web/20251209103121/https://www.llamaindex.ai/pricing |
| https://mastra.ai/pricing | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-11 | not compared | http://web.archive.org/web/20251211185507/https://mastra.ai/pricing |
| https://flowiseai.com/ | 200 | not retrieved (CDX unreachable). **partial** | closest to 2025-12-08: 2025-12-09 | not compared | http://web.archive.org/web/20251209210047/https://flowiseai.com/ |
| https://www.getzep.com/pricing | 200 (redirects to https://www.getzep.com/pricing/) | not retrieved. Availability returned 429, not retried. **partial** | — | not compared | none retrieved |

## Not done

- The "near today" (2026-12-08) check was not run for any URL. It was out of budget after the access failures.
- Timestamps 20260308, 20260608 and 20260908 were not checked for any URL except Temporal (20260308 only).
- No snapshot body was fetched, so no headline price (plan price, per-unit rate, free-tier limit) was compared. **No change is claimed for any URL.**

## Follow-ups

- Re-run from an environment that can reach `web.archive.org`. The CDX list (`collapse=digest`) is the only way to get distinct-digest counts, and the snapshot fetch is needed for the comparison.
- Retry Zep and Temporal after the rate limit clears.
- Investigate the Langfuse availability 403. It may be transient.
