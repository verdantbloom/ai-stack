# Clerk brief: price-frameworks-tools-h1 (Haiku) - Wayback price history, mechanical only

Your agent name is price-frameworks-tools-h1. Do NOT edit any wiki page. Write only pricing/reports/price-frameworks-tools-h1.md.
Do not research prices; just do this mechanical check.

For EACH URL below:
1. Check it resolves: `curl -sL -A "Mozilla/5.0" -o /dev/null -w "%{http_code} %{url_effective}" <url>` (one plain command).
2. CDX list: `curl -s "https://web.archive.org/cdx/search/cdx?url=<url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"`
   (distinct digests = the page changed). If empty, also try the closest snapshot with
   `curl -s "https://archive.org/wayback/available?url=<url>&timestamp=20251208"` and timestamps 20260308, 20260608, 20260908.
3. If there are snapshots near 2025-12-08 and near today, fetch the OLDEST one since 2025-12-01 and the NEWEST one
   (WebFetch on https://web.archive.org/web/<timestamp>/<url>) and compare the headline prices (plan prices, per-unit
   rates, free-tier limits). Copy numbers word for word. If the snapshot fails to load, say so.
4. Write one line per URL into your report as soon as it is done (write the report after the first URL and extend it):
   `| url | http status | snapshots since 2025-12-01 (count of distinct digests) | date | old value -> new value | snapshot URLs |`
   or `no change found (Wayback checked <timestamps>)`, or `no snapshots`. Never guess a change.

URLs (pricing pages):
1. https://brave.com/search/api/
2. https://exa.ai/pricing
3. https://www.tavily.com/pricing
4. https://www.firecrawl.dev/pricing
5. https://browser-use.com/pricing
6. https://www.browserbase.com/pricing
7. https://e2b.dev/pricing
8. https://www.daytona.io/pricing
9. https://composio.dev/pricing
10. https://www.pinecone.io/pricing/
11. https://qdrant.tech/pricing/
12. https://weaviate.io/pricing
13. https://zilliz.com/pricing
14. https://mem0.ai/pricing
15. https://www.trychroma.com/pricing

Budget is small: if a URL takes more than 3 tool calls, mark it "partial" and move on. Final reply: the report text.
