# Clerk brief: price-platforms-h2 (Haiku) - Wayback price history, mechanical only

You are a clerk. Do NOT edit any wiki page. Do NOT start agents. Write only pricing/reports/price-platforms-h2.md.
Your Bash tool allows only curl, python3 and ls; use curl for each request (one plain command per call).

## URLs (product slug: pricing URL)
1. langgraph-platform: https://www.langchain.com/pricing
2. langgraph-platform (docs): https://docs.langchain.com/langsmith/billing
3. letta-cloud: https://www.letta.com/pricing
4. mistral-agents-api: https://mistral.ai/pricing
5. oci-generative-ai-agents: https://www.oracle.com/artificial-intelligence/generative-ai/generative-ai-service/pricing/
6. openai-agents-api: https://openai.com/api/pricing/
7. openai-agents-api (docs): https://platform.openai.com/docs/pricing
8. snowflake-cortex-agents: https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf (a PDF: only list digest changes; do not fetch PDF snapshots)
9. watsonx-orchestrate: https://www.ibm.com/products/watsonx-orchestrate/pricing
10. databricks-agent-bricks: https://www.databricks.com/product/pricing (step 1 only, plus CDX count)

## Steps for each URL
1. Does it resolve today? `curl -s -o /dev/null -w "%{http_code} %{url_effective}" -L -A "Mozilla/5.0" <url>`
   Record the HTTP code and final URL.
2. CDX list: `curl -s "https://web.archive.org/cdx/search/cdx?url=<url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"`
   Record how many distinct digests (= page versions) since 2025-12-01, with their timestamps.
3. Closest snapshots: `curl -s "https://archive.org/wayback/available?url=<url>&timestamp=<ts>"` for ts in
   20251208, 20260308, 20260608, 20260908. Record the snapshot URL each returns (or "none").
4. Where the digest changed, fetch the oldest and newest snapshot (WebFetch on the web.archive.org URL, ask for
   "every price, rate and unit on the page, word for word") and compare. Report only price/rate/unit/plan changes
   you actually read: date of first snapshot showing the new value | old value -> new value | snapshot URL.
   Many digest changes are only layout; if no price changed say "no price change seen".
   If there are many digests, compare only the oldest (around 2025-12) and newest; limit yourself to about 4
   snapshot fetches per URL.
Never guess a value. If a snapshot will not load, write "snapshot did not load".

## Report: pricing/reports/price-platforms-h2.md
Write it after the FIRST URL and extend it after each URL (your budget is small). Per URL:
`### <slug>` then: resolves: <code> <final url> | digests since 2025-12-01: N (timestamps) | snapshots: 20251208 -> url,
20260308 -> url, 20260608 -> url, 20260908 -> url | changes: table date | old -> new | snapshot URL, or "no price
change seen (compared <ts1> and <ts2>)" or "not compared".
Your final reply: the report text.
