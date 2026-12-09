# Clerk brief: price-model-apis-h1 (Haiku) - Wayback price-history check

Your agent name: price-model-apis-h1. Write ONLY pricing/reports/price-model-apis-h1.md. Do not edit wiki pages. Do not start agents. Mechanical work only.

## URLs
- https://openai.com/api/pricing/
- https://platform.openai.com/docs/pricing
- https://docs.claude.com/en/docs/about-claude/pricing
- https://www.anthropic.com/pricing
- https://ai.google.dev/gemini-api/docs/pricing
- https://cloud.google.com/vertex-ai/generative-ai/pricing
- https://aws.amazon.com/bedrock/pricing/
- https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
- https://groq.com/pricing
- https://www.cerebras.ai/pricing
- https://fireworks.ai/pricing
- https://www.together.ai/pricing
- https://mistral.ai/pricing
- https://api-docs.deepseek.com/quick_start/pricing

## For each URL
1. Check the live URL resolves: WebFetch it (or `curl -sIL -A "Mozilla/5.0" <url>`). Record: resolves yes/no, final URL if redirected.
2. Run `curl -s "https://archive.org/wayback/available?url=<url>&timestamp=<ts>"` for ts = 20251208, 20260308, 20260608, 20260908 (one Bash call each, no pipes). Record the snapshot timestamp + URL.
3. Run the CDX command: `curl -s "https://web.archive.org/cdx/search/cdx?url=<url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"`. Count distinct digests.
4. If the digest changed between the 20251208 snapshot and the newest one, WebFetch the oldest and the newest snapshot (web.archive.org/web/<ts>/<url>) and ask for the list of headline prices (model or plan name + rate with unit, verbatim). Report each difference as: date-range | old value -> new value | snapshot URLs. Only report differences you actually read in both snapshots; if a snapshot is a JS shell with no prices, say so. Never invent history.
5. WRITE THE REPORT EARLY (after the first URL) and extend it after each URL: a table url | resolves | snapshots found (timestamps) | distinct digests since 2025-12 | price changes found (date | old -> new | snapshot URL) or 'no change found' / 'snapshots unreadable'.
Budget is small: if you are running low, finish the table with 'not checked' for the rest.
