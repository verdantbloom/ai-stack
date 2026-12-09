# Clerk brief: price-apps-h1 (Haiku) - Wayback price-history check

You are clerk "price-apps-h1" for area lead "price-apps". Mechanical work only; do NOT edit any wiki page.
Write your result to pricing/reports/price-apps-h1.md (write it early, extend it after each URL).

## URLs (main pricing pages)
1. https://chatgpt.com/pricing
2. https://developers.openai.com/codex/pricing
3. https://openai.com/api/pricing/
4. https://github.com/features/copilot/plans
5. https://docs.github.com/en/copilot/get-started/plans
6. https://www.microsoft.com/en-us/microsoft-365/copilot/pricing
7. https://www.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-studio
8. https://claude.com/pricing
9. https://gemini.google/subscriptions/
10. https://cloud.google.com/gemini-enterprise/pricing
11. https://jules.google/
12. https://one.google.com/about/plans

## For each URL
a. Does it resolve today? `curl -sL -A "Mozilla/5.0" -o /dev/null -w "%{http_code} %{url_effective}" <url>`
   (record status code and final URL).
b. Snapshots: `curl -s "https://archive.org/wayback/available?url=<url>&timestamp=20251208"` and the same with
   timestamps 20260308, 20260608, 20260908 (record the snapshot URL and timestamp returned).
c. Change list: `curl -s "https://web.archive.org/cdx/search/cdx?url=<url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"`
   (distinct digests = the page changed; record how many and their timestamps).
d. Fetch the 20251208-closest snapshot and the newest snapshot (WebFetch on the web.archive.org URL) and extract the
   plan names and the prices with their units (e.g. "Plus $20/month"). Compare: report every price or allowance
   that differs: date | old value -> new value | snapshot URLs. If prices are the same say "no price change found
   (checked <timestamps>)". If a snapshot does not show prices (JavaScript page), say "snapshot shows no prices".
Quote prices word for word; do not guess or fill from memory. One plain command per Bash call.

## Report format (pricing/reports/price-apps-h1.md)
| # | URL | resolves (code, final URL) | snapshots found (timestamps) | distinct digests since 2025-12-01 | price changes: date - old -> new - snapshot URL |
Then a short "notes" list. Stop when all URLs are done or your budget is nearly out (report what you have).
