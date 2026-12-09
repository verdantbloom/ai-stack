# price-model-apis-h2 — Wayback price-history check

Clerk brief: mechanical Wayback check of 13 pricing/licence URLs. Run date: 2026-12-08.
Only this report was written. No wiki pages were edited. No agents were started.

## Outcome

- **Live resolution:** 13 of 13 checked. 10 return HTTP 200 directly. 3 redirect (noted per row) and the final page returns 200.
- **Wayback snapshot lookup (archive.org availability API):** complete for all 13 URLs at the four timestamps, with a few gaps noted per row.
- **Distinct-digest counts (step 3): not done.** The CDX endpoint refused connections (curl exit 7) on every attempt, including retries after web.archive.org briefly answered.
- **Snapshot text reads (step 4): not done.** The snapshot pages themselves refused connections on the retries. So no price-change diff was verified. No price change is claimed in this report.

## Access notes

- Live checks: `curl -sIL -A "Mozilla/5.0" <url>`.
- Snapshot lookup: `https://archive.org/wayback/available?...`. Rate-limited (HTTP 429) for about 15 minutes during the run. Two lookups timed out at 5 s and were retried.
- `https://web.archive.org/cdx/...` and `https://web.archive.org/web/timemap/...` refused connections (exit 7) on all attempts.
- `https://web.archive.org/web/20251209094043/https://openrouter.ai/pricing` answered once with HTTP 200 (HEAD), so web.archive.org is intermittently reachable. The later HEAD of the 20260908 snapshot refused.

## Results

| url | resolves | snapshots found (timestamps) | distinct digests since 2025-12 | price changes found |
|---|---|---|---|---|
| https://openrouter.ai/pricing | yes, HTTP 200, no redirect | 20251209094043 · 20260308050158 · 20260608135624 · 20260908165422 | not counted (CDX unreachable) | snapshots unreadable |
| https://openrouter.ai/docs/faq | yes, HTTP 200, no redirect | 20251210001337 · 20260313212108 · 20260610064250 · 20260902160935 | not counted (CDX unreachable) | snapshots unreadable |
| https://portkey.ai/pricing | yes after redirect: HTTP 308 to https://www.paloaltonetworks.com/ai-security/ai-gateway?utm_source=portkey&utm_medium=referral&utm_campaign=prisma_airs&utm_content=contact_us_form#contact (final 200). The page is no longer served by Portkey. | 20251210035829 · 20260304090551 · 20260517124648 · 20260903223023 | not counted (CDX unreachable) | snapshots unreadable |
| https://developers.cloudflare.com/ai-gateway/reference/pricing/ | yes, HTTP 200, no redirect | 20251107120742 · 20260308010350 · 20260610125822 · 20261001212008 | not counted (CDX unreachable) | snapshots unreadable |
| https://huggingface.co/pricing | yes, HTTP 200, no redirect | 20251208114936 · 20260308223256 · 20260608155944 · 20260908220349 | not counted (CDX unreachable) | snapshots unreadable |
| https://huggingface.co/docs/inference-providers/pricing | yes, HTTP 200, no redirect | 20251210014512 · 20260307210635 · 20260604073340 · 20260916102428 | not counted (CDX unreachable) | snapshots unreadable |
| https://huggingface.co/docs/inference-endpoints/pricing | yes, HTTP 200, no redirect | 20251130162452 · 20260421230842 · 20261205164256 | not counted (CDX unreachable) | snapshots unreadable |
| https://ollama.com/pricing | yes, HTTP 200, no redirect | 20260121043716 · 20260306145033 · 20260608235734 · 20260909165337 | not counted (CDX unreachable) | snapshots unreadable |
| https://www.anyscale.com/pricing | yes, HTTP 200, no redirect | 20251115022124 · 20260304081138 · 20260708145029 · 20260914111230 | not counted (CDX unreachable) | snapshots unreadable |
| https://www.nvidia.com/en-us/data-center/products/ai-enterprise/ | yes, HTTP 200, no redirect | 20251209202413 · 20260307193602 · 20260609153231 · 20260909124355 | not counted (CDX unreachable) | snapshots unreadable |
| https://docs.litellm.ai/docs/enterprise | yes, HTTP 200, no redirect | 20251214041319 · 20260307174620 · 20260608045120 · 20260909002202 | not counted (CDX unreachable) | snapshots unreadable |
| https://ai.google.dev/gemma/terms | yes after redirect: HTTP 301 to https://gemma.ai/resources/terms/ (final 200) | 20251210213937 · 20260309093010 · 20260605103628 · 20260905015048 | not counted (CDX unreachable) | snapshots unreadable |
| https://www.llama.com/llama4/license/ | yes after redirect: HTTP 301 to https://developer.meta.com/ai/llama4/license/, then 301 to https://dev.meta.ai/llama/llama4/license/ (final 200). llama.com did not keep the page. | none for 20251208 (lookup timed out twice); 20260313094723 · 20260615171120 | not counted (CDX unreachable) | snapshots unreadable; no snapshot near 2025-12-08 found |

Lookup notes: the 20260608 lookup for openrouter.ai/docs/faq timed out once and succeeded on retry. The 20251208 lookup for llama4 timed out on both tries, so no snapshot near 2025-12-08 is recorded.

## Follow-ups

- Re-run the CDX digest count (`https://web.archive.org/cdx/search/cdx?...`) and the snapshot reads when web.archive.org is stable. The 13 snapshot lists above are the input for that run.
- Portkey's pricing page now redirects to a Palo Alto Networks AI-gateway page. Any Portkey pricing claim in the wiki should be checked against that redirect target, not against the old page.
- The live OpenRouter pricing page advertises `/pricing.md` (Link header `rel="alternate"; type="text/markdown"`), and the FAQ advertises `/docs/faq.md`. Those are cleaner sources for a future text diff than the HTML snapshots.
- The Llama 4 license has no snapshot near 2025-12-08 in the availability API. Use the 2026-03-13 snapshot as the oldest reference if the licence history matters.
