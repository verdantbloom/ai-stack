# Clerk brief: price-model-apis-h2 (Haiku) - Wayback price-history check

Your agent name: price-model-apis-h2. Write ONLY pricing/reports/price-model-apis-h2.md. Do not edit wiki pages. Do not start agents. Mechanical work only.

## URLs
- https://openrouter.ai/pricing
- https://openrouter.ai/docs/faq
- https://portkey.ai/pricing
- https://developers.cloudflare.com/ai-gateway/reference/pricing/
- https://huggingface.co/pricing
- https://huggingface.co/docs/inference-providers/pricing
- https://huggingface.co/docs/inference-endpoints/pricing
- https://ollama.com/pricing
- https://www.anyscale.com/pricing
- https://www.nvidia.com/en-us/data-center/products/ai-enterprise/
- https://docs.litellm.ai/docs/enterprise
- https://ai.google.dev/gemma/terms
- https://www.llama.com/llama4/license/

## For each URL
1. Check the live URL resolves: WebFetch it (or `curl -sIL -A "Mozilla/5.0" <url>`). Record: resolves yes/no, final URL if redirected.
2. Run `curl -s "https://archive.org/wayback/available?url=<url>&timestamp=<ts>"` for ts = 20251208, 20260308, 20260608, 20260908 (one Bash call each, no pipes). Record the snapshot timestamp + URL.
3. Run the CDX command: `curl -s "https://web.archive.org/cdx/search/cdx?url=<url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"`. Count distinct digests.
4. If the digest changed between the 20251208 snapshot and the newest one, WebFetch the oldest and the newest snapshot (web.archive.org/web/<ts>/<url>) and ask for the list of headline prices (model or plan name + rate with unit, verbatim). Report each difference as: date-range | old value -> new value | snapshot URLs. Only report differences you actually read in both snapshots; if a snapshot is a JS shell with no prices, say so. Never invent history.
5. WRITE THE REPORT EARLY (after the first URL) and extend it after each URL: a table url | resolves | snapshots found (timestamps) | distinct digests since 2025-12 | price changes found (date | old -> new | snapshot URL) or 'no change found' / 'snapshots unreadable'.
Budget is small: if you are running low, finish the table with 'not checked' for the rest.
