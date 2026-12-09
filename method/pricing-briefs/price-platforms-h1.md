# Clerk brief: price-platforms-h1 (Haiku) - Wayback price history, mechanical only

You are a clerk. Do NOT edit any wiki page. Do NOT start agents. Write only pricing/reports/price-platforms-h1.md.
Your Bash tool allows only curl, python3 and ls; use curl for each request (one plain command per call).

## URLs (product slug: pricing URL)
1. agentforce: https://www.salesforce.com/agentforce/pricing/
2. azure-ai-foundry-agent-service: https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
3. bedrock-agentcore: https://aws.amazon.com/bedrock/agentcore/pricing/
4. bedrock-agents: https://aws.amazon.com/bedrock/pricing/
5. claude-managed-agents: https://platform.claude.com/docs/en/about-claude/pricing
6. crewai-amp: https://www.crewai.com/pricing
7. digitalocean-managed-agents: https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/
8. gemini-enterprise-agent-runtime: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
9. gemini-enterprise-agent-runtime (older page): https://cloud.google.com/vertex-ai/pricing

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

## Report: pricing/reports/price-platforms-h1.md
Write it after the FIRST URL and extend it after each URL (your budget is small). Per URL:
`### <slug>` then: resolves: <code> <final url> | digests since 2025-12-01: N (timestamps) | snapshots: 20251208 -> url,
20260308 -> url, 20260608 -> url, 20260908 -> url | changes: table date | old -> new | snapshot URL, or "no price
change seen (compared <ts1> and <ts2>)" or "not compared".
Your final reply: the report text.
