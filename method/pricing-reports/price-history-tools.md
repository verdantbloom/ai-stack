# price-history-tools report (2026-12-08)

Method: raw Wayback snapshots (`web.archive.org/web/<ts>id_/<url>`), tags stripped, rates searched in text and embedded JSON. Scripts and downloads: `pricing/reports/_hist/`. Result labels are VERIFIED-ARCHIVE unless noted. Each page's "**Price history (last 12 months):**" line and "## Sources" were edited; nothing else.

Note: the earlier "no server-rendered prices" conclusions for e2b, exa, firecrawl, trigger-dev and pinecone were wrong for the raw `id_` snapshots; the prices are in them. Wayback sometimes answered HTTP 429 or an empty body; those were retried.

| page | URL | snapshots read | result |
|---|---|---|---|
| e2b | e2b.dev/pricing | 2025-12-06, 2026-03-08, 2026-06-06, 2026-09-04 | no change (vCPU $0.000014/s, RAM $0.0000045/GiB/s, Pro $150/mo, Hobby $100 one-time) |
| exa | exa.ai/pricing | 2025-12-07, 2026-03-12, 2026-06-08, 2026-09-11 | CHANGED: Search $5 (1-25 results) -> $7/1k (1-10) +$1/1k extra results; Deep $15 -> $12 (+$3 reasoning) -> $12-15; free "$10 credits" -> 1,000 free requests/mo -> "$20 on sign-up + $10/mo"; Monitors $15/1k added (docs now say $2/1k: unreconciled) |
| firecrawl | firecrawl.dev/pricing | 2025-12-08 (empty stub), 2026-03-11, 2026-06-10, 2026-09-12 | CHANGED: free 500 one-time -> 1,000/mo; Hobby 3,000 -> 5,000 credits; concurrency Standard 50->25, Growth 100->50, Scale 150->100; extra-credit packs $9/1k -> $1 per 1k etc.; annual plan prices $16/$83/$333/$599 unchanged |
| browserbase | browserbase.com/pricing | 2025-12-30, 2026-03-21, 2026-06-06, 2026-09-07 | CHANGED: Free concurrency 1 -> 3; Search ($7/1k) and Fetch meters added by 2026-03-21; search $7 -> $5/1k default by today (page vs docs differ); $20/$99, $0.12/$0.10 per browser hour, $12/$10 per GB unchanged |
| pinecone | pinecone.io/pricing/ | 2025-12-12, 2026-03-10 (2026-06 shell, 2026-09 empty) | CHANGED by today: Builder plan ($20) added; RU $16 -> $16-18/M; WU $4 -> $4-4.50/M; import $1 -> $0.25/GB; Standard $50 minimum unchanged; date not narrowed |
| langfuse | langfuse.com/pricing | none | not determinable: site excluded from the Wayback Machine (HTTP 403) |
| langsmith | langchain.com/pricing | 2025-12-01, 2026-03-09, 2026-06-08, 2026-09-13 | CHANGED: base trace $0.50 -> $2.50 -> $5.00 per 1k (last step CALCULATED from calculator constants); extended upgrade $4.50 -> $2.50/1k; extended $5.00/1k, seat $39, 5k/10k included unchanged; 2026-10-01 Agent Server change kept |
| braintrust | braintrust.dev/pricing | 2025-12-03, 2026-03-03, 2026-06-07, 2026-09-14 | CHANGED: Free -> Starter with overage $4/GB and $2.50/1k scores; credits meter added; 1M-span limit removed; Pro retained-data $3/GB -> $0.50/GB/mo; Pro $249, 5 GB + $3/GB, 50k scores + $1.50/1k unchanged |
| trigger-dev | trigger.dev/pricing | 2025-12-09, 2026-03-07, 2026-06-15 (none near 2026-09) | CHANGED: Realtime add-on $10 per 100 -> per 1,000; custom-dashboards add-on added; Pro Realtime included 500 -> 1000+ by today; compute and plan rates unchanged |
| inngest | inngest.com/pricing | 2025-12-05, 2026-05-07, 2026-06-06, 2026-09-09 | CONFIRMED: Pro $75 -> $99/mo between 2026-06-06 and 2026-09-09; Business $499 not in any snapshot (added after 2026-09-09); observability meters added |
| livekit-agents | livekit.io/pricing | 2025-12-10, 2026-03-09, 2026-09-23 (none for 2026-06) | CHANGED: observability $0.00005 -> $0.00003 per entry; noise-cancellation line $0.0012/min added; other rates unchanged |
| n8n | n8n.io/pricing/ | 2025-12-09, 2026-03-11, 2026-06-11, 2026-09-08 | plan prices unchanged (20/50/667 EUR, 2.5K/10K/40K executions); AI credits 50/150 builder credits -> 2,300 / up to 13,700 per month by 2026-09, today's page says 1,600 / 9,600 (unreconciled) |
| dify | dify.ai/pricing | 2025-12-15, 2026-03-04, 2026-06-08, 2026-09-03 | no change ($59/$590, $159/$1590, 200/5,000/10,000 credits); 2026-12-14 change is after the last snapshot |
| mastra | mastra.ai/pricing | 2025-12-11, 2026-04-01, 2026-09-08 | no prices before Q1 2026 ("Pricing launches Q1 2026"); by 2026-09-08 Starter free / Teams $250; today's page differs (Starter $25 tier, GB-hour/vCPU-hour meters): changed after 2026-09-08 |
| vercel-ai-sdk | vercel.com/docs/ai-gateway/pricing | 2025-12-20, 2026-03-01, 2026-06-06, 2026-09-16 | CHANGED: add-on surcharges (reporting $0.075 / $5 per 1k, allowlist and ZDR $0.10/1k) appeared by 2026-06-06; Trace Drains ($0.05/1k traces, $0.50/GB) by 2026-09-16; free tier limited to a model subset; $5/mo credit and zero markup unchanged |
| qdrant | qdrant.tech/pricing/ | 2025-11-27, 2026-03-09, 2026-06-12 (2026-09 shell) | CHANGED: Hybrid Cloud "$0.014 per hour" -> "Custom Price on request" by 2026-03-09; no other unit rates printed |
| weaviate | weaviate.io/pricing | 2025-12-09, 2026-09-14 (2026-03, 2026-06 shells) | CHANGED: Free Trial (14 days) -> Free Forever; Plus $280 plan removed; Premium from $400; Flex dimensions $0.000745 -> $0.00465/1M, storage $0.255 -> $0.12/GiB; further changes by today (dedicated storage, backups, Premium "contact sales") |
| milvus | zilliz.com/pricing | 2025-11-13, 2026-03-10, 2026-06-10, 2026-09-14 | CHANGED between 2026-03-10 and 2026-06-10: Standard dedicated $99 -> $126, Enterprise $155 -> $197; per million vectors: perf $65 -> $63, capacity $20 -> $16, tiered $7 -> $5 (capacity per CU roughly doubled); no change after |
| chroma | trychroma.com/pricing | 2025-12-04, 2026-03-02, 2026-06-15, 2026-09-14 | no change ($2.50/GiB written, $0.33/GiB-month, $0.0075/TiB, $0.09/GiB, $0 + $5 credits, Team $250 + $100) |
| composio | composio.dev/pricing | 2025-12-07, 2026-03-01, 2026-05-31, 2026-09-08 | CHANGED between 2026-05-31 and 2026-09-08: free 20K -> 100K tool calls; $29 plan 200K calls + $0.299/1k -> usage credit + rate card ($0.0003/call); $229 / 2M plan removed |
| modal | modal.com/pricing | not re-run | skipped: line already carries dated VERIFIED-ARCHIVE rates (outside "not checked / no dated change") |
| runpod | runpod.io/pricing | 2025-12-07, 2026-03-13, 2026-06-11, 2026-09-11 | 2026-03 rates JS-rendered; June -> Sept Secure Cloud H100 SXM $3.29 -> $3.49, B200 $5.89 -> $6.79, A100 $1.39/$1.49 -> $1.59, 4090 $0.69 -> $0.74; today's table rates are higher than all snapshots (unreconciled) |
| aws-ec2 | aws.amazon.com/ec2/pricing/on-demand/ | 2025-12-08, 2026-03-09, 2026-06-08 | on-demand p5 history not determinable (rate table loaded from a separate feed; no "p5" in the snapshots); Capacity Block history kept |
| docker | docker.com/pricing/ | 2025-12-10, 2026-03-08, 2026-06-10, 2026-09-10 | seat prices unchanged ($9/$11, $15/$16, $24); Hardened Images "Starting at $5k/repo" first seen 2026-03-08; Sandboxes hourly rates not in any snapshot |
| pipecat | daily.co/pricing/pipecat-cloud/ | 2025-12-08, 2026-02-26, 2026-07-26, 2026-08-28 | CHANGED: recording split into audio $0.005 / audio+video $0.01349 / storage $0.003 per min; SIP $0.005 -> "$0.003 - $0.02 per minute"; agent rates unchanged |
| agno | agno.com/pricing | 2025-12-10, 2026-02-25, 2026-06-05, 2026-09-01 | prices unchanged ($150/mo, $30 seat, $95 connection); included seats 4 -> 3 between 2026-06-05 and 2026-09-01; plan label Starter -> Pro |
| arize-phoenix | arize.com/pricing | 2025-11-24, 2026-02-23, 2026-06-07, 2026-09-14 | CHANGED: AX Pro 100k -> 50k spans, 50 GB -> 10 GB; published overage ($10/M traces, $3/GB) removed; retention Free 7 -> 15 d, Pro 15 -> 30 d; $50 unchanged |
| promptfoo | promptfoo.dev/pricing/ | 2025-11-22, 2026-03-10, 2026-06-06, 2026-09-20 | no change (Community free, 10k probes/mo; Enterprise and On-Premise custom; no dollar figures) |
| brave-search-api | brave.com/search/api/ (dashboard URL blocked, HTTP 403) | 2025-12-10, 2026-03-09, 2026-06-10, 2026-09-08 | CHANGED: Free AI (2,000 queries/mo) + Base $5/1k + Pro $9/1k -> $5 free monthly credit, Search $5/1k, Answers $4/1k + $5/M tokens |
| haystack | deepset.ai/pricing | 2025-12-17, 2026-05-14, 2026-11-02 | no change (Studio $0, Enterprise custom) |

## Follow-ups
- Pages whose current Pricing table conflicts with the latest snapshot and should be re-read: exa (Monitors $2 vs $15/1k), n8n (AI credits), browserbase (search $7 vs $5), runpod (GPU hourly rates), mastra (Starter $25 tier), weaviate (dedicated storage and backups).
- Langsmith: extended-retention days are 400 in the snapshots but 180 on the current page.
- Dify's 2026-12-14 plan change cannot be seen in the archive yet.
- modal was not touched.
