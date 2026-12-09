# price-frameworks-tools-h1: Wayback price-history mechanical check

Run date: 2026-12-08. Agent: price-frameworks-tools-h1 (Haiku). No wiki page was edited. Only this report was written.

## Result summary
- Resolve check: all 15 URLs return HTTP 200.
- CDX digest lists: could not be run for any URL. `web.archive.org` refused connections (curl exit 7, "Failed to connect to web.archive.org port 443"). This was reproduced on a single call.
- Fallback: `archive.org/wayback/available` is reachable. It gave the closest snapshot to 2025-12-08 and to 2026-09-08. It returns one snapshot per query, not a digest list.
- Content comparison: not done. Snapshot URLs point at `web.archive.org`, which is unreachable, so no old/new headline prices could be fetched. No row below says "no change found". That claim needs the CDX list plus both snapshots, which I could not load.
- Five URLs hit HTTP 429 (rate limit) on the availability API and are marked partial.

## Method notes
- Resolve: `curl -sL -A "Mozilla/5.0" -o /dev/null -w "%{http_code} %{url_effective}" <url>`.
- Composio's brief URL redirects to `https://composio.dev/pricing/for-you` (HTTP 200).
- CDX (brief step 2): `https://web.archive.org/cdx/search/cdx?url=<url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest`. Failed for all 15 URLs.
- Availability API: `https://archive.org/wayback/available?url=<url>&timestamp=20251208` and `...&timestamp=20260908`. Timestamps 20260308 and 20260608 were not queried, because of the rate limit and the failed CDX step.
- Snapshot timestamps are from the API response. "Since 2025-12-01" is not verified for the list, because the API returns only the closest match.

## Table

| url | http status | snapshots since 2025-12-01 (count of distinct digests) | date | old value -> new value | snapshot URLs |
|---|---|---|---|---|---|
| https://brave.com/search/api/ | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-10 (nearest to 2025-12-08); 2026-09-08 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251210162631/https://brave.com/search/api/ ; http://web.archive.org/web/20260908073629/https://brave.com/search/api/ |
| https://exa.ai/pricing | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-07 (nearest to 2025-12-08); 2026-09-11 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251207213845/https://exa.ai/pricing ; http://web.archive.org/web/20260911123008/https://exa.ai/pricing |
| https://www.tavily.com/pricing | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2026-01-23 (nearest to 2025-12-08; no nearer snapshot returned); 2026-09-12 (nearest to 2026-09-08) | not compared (snapshot text not fetchable). Note: no snapshot between 2025-12-01 and 2026-01-23 was returned, so the "oldest since 2025-12-01" snapshot is unknown. | http://web.archive.org/web/20260123154734/https://www.tavily.com/pricing ; http://web.archive.org/web/20260912130508/https://www.tavily.com/pricing |
| https://www.firecrawl.dev/pricing | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-08 22:49 (nearest to 2025-12-08); 2026-09-12 13:08 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251208224929/https://www.firecrawl.dev/pricing ; http://web.archive.org/web/20260912130830/https://www.firecrawl.dev/pricing |
| https://browser-use.com/pricing | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-07 03:53 (nearest to 2025-12-08); 2026-09-07 13:49 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251207035322/https://browser-use.com/pricing ; http://web.archive.org/web/20260907134948/https://browser-use.com/pricing |
| https://www.browserbase.com/pricing | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-30 04:02 (nearest to 2025-12-08); 2026-09-07 12:04 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251230040212/https://www.browserbase.com/pricing ; http://web.archive.org/web/20260907120407/https://www.browserbase.com/pricing |
| https://e2b.dev/pricing | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-06 19:48 (nearest to 2025-12-08); 2026-09-04 05:23 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251206194823/https://e2b.dev/pricing ; http://web.archive.org/web/20260904052328/https://e2b.dev/pricing |
| https://www.daytona.io/pricing | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-14 07:16 (nearest to 2025-12-08); 2026-09-03 12:59 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251214071644/https://www.daytona.io/pricing ; http://web.archive.org/web/20260903125938/https://www.daytona.io/pricing |
| https://composio.dev/pricing (redirects to /pricing/for-you) | 200 | unavailable (CDX unreachable); 2025-12-08 query timed out; 1 snapshot found for 2026-09-08 | 2026-09-04 10:26 (nearest to 2026-09-08) | not compared (snapshot text not fetchable); no 2025-12 snapshot known | http://web.archive.org/web/20260904102659/https://composio.dev/pricing |
| https://www.pinecone.io/pricing/ | 200 | unavailable (CDX unreachable); 2 closest snapshots found | 2025-12-12 23:42 (nearest to 2025-12-08); 2026-09-09 22:56 (nearest to 2026-09-08) | not compared (snapshot text not fetchable) | http://web.archive.org/web/20251212234241/https://www.pinecone.io/pricing/ ; http://web.archive.org/web/20260909225602/https://www.pinecone.io/pricing/ |
| https://qdrant.tech/pricing/ | 200 | partial: availability API returned HTTP 429 for both queries; CDX unreachable | n/a | not checked | none found |
| https://weaviate.io/pricing | 200 | partial: availability API returned HTTP 429 for both queries (a retry also 429); CDX unreachable | n/a | not checked | none found |
| https://zilliz.com/pricing | 200 | partial: availability API returned HTTP 429 for both queries; CDX unreachable | n/a | not checked | none found |
| https://mem0.ai/pricing | 200 | partial: availability API returned HTTP 429 for both queries; CDX unreachable | n/a | not checked | none found |
| https://www.trychroma.com/pricing | 200 | partial: availability API returned HTTP 429 for both queries; CDX unreachable | n/a | not checked | none found |

## Follow-ups
- Re-run the CDX digest list for all 15 URLs from an environment that can reach `web.archive.org`. Digest counts and oldest/newest snapshots depend on it.
- Retry qdrant, weaviate, zilliz, mem0 and trychroma after the rate limit clears. Their rows are still open.
- Fetch the oldest and newest snapshots and compare headline prices. Snapshot text is needed before any "no change found" or change claim can be made.
- Composio: the brief URL redirects to `/pricing/for-you`. Check whether the Wayback history for the brief URL and the redirect target differ.
- Tavily: no snapshot between 2025-12-01 and 2026-01-23 came back. Check the CDX list for an earlier December snapshot.
