# Report: price-frameworks-tools-s4 (L5 vector databases and memory stores), checked 2026-12-08

All 9 pages have a "## Pricing" section (inserted before "## Sources", sources appended). Model tokens excluded (L7).
Scenario index: 1M x 1536-dim float32 = 1,000,000 x 1,536 x 4 bytes = 6.144 GB (5.722 GiB) of raw vectors; used instead of "1 GB" because every vector store bills what it holds (the 1 GB figure is source text). S1 = 20 queries; S2 = 2,000 queries + 1 month storage; S3 = 120,000 queries/month (memory: 120,000 retrievals + 6,000 adds); S4 = S3 + 10 seats where seats are priced.

## Results (CALCULATED unless stated)
| product | S1 | S2 | S3 | S4 | note |
|---|---|---|---|---|---|
| Pinecone (Standard) | usage $0.0020-0.0022 (123.04 RU); bill floor $50 | $2.23-2.25 usage, billed $50 (Builder $20 flat) | $13.84-15.32 usage, billed $50 (Builder $20) | same as S3 (no seat price) | RU = 1 per GB of namespace, min 0.25: 6.152 GB = 6.152 RU/query |
| Chroma Cloud | $0.00084 | $1.97/mo (+ $14.31 one-time write) | $6.92/mo (+ $14.31 first month) | $6.92 (Starter allows 10 members); Team $250 + usage | query = 0.005588 TiB x $0.0075 = $0.0000419 |
| Zilliz Cloud / Milvus (serverless) | $0.002 | ~$0.35 (storage rate borrowed from a dedicated docs example) | ~$12.15 | same | 25 vCU/query on 1M 1536-dim; $4/M vCU. Free cluster too small (5 GB) |
| Weaviate Cloud (Flex) | $45 minimum | $45 (usage ~$7.83) | $45 | $45 | "from" prices, time unit of dimension rate not printed |
| Qdrant Cloud | n/a (rate UNVERIFIED) | n/a | n/a | n/a | rates only in the interactive calculator |
| LanceDB | $0 embedded / Enterprise contact sales | same | same | same | /pricing redirects to /contact |
| pgvector | $0 extension; host-priced | same | same | same | |
| Mem0 | $0 | $0 | adds within free limit; retrieval overage rate unpublished: n/a ($ on provider for adds: $21.30-32.04) | same | |
| Zep | $0 | $0 | $0 on Free (6,000 credits at <=350 B/add); $125 Flex if >10,000 credits | $125 Flex or $375 Flex Plus (MCP seats 5/15) | |

## Per product
### Pinecone - https://www.pinecone.io/pricing/ (+ docs.pinecone.io/guides/manage-cost/understanding-cost.md)
Meters (vendor name | function): Read unit | query/fetch/list/full-text search; Write unit | upsert/update/delete; Storage GB-month | index size; Egress GB | bytes returned by reads; Import GB; Backup GB-month; Restore GB; Embedding tokens; Rerank requests/units; Assistant tokens/storage.
Rates (Standard): RU "$16-$18 per million (varies by cloud and region)"; WU "$4-$4.50 per million"; storage "$0.33/GB/mo"; egress "$0.10/GB"; import "$0.25 per GB"; backup "$0.10/GB/mo"; restore "$0.15 per GB". Enterprise: RU $24-$27/M, WU $6-$6.75/M.
Fine print: "A query uses 1 RU for every 1 GB of namespace size, with a minimum of 0.25 RUs per query" and top_k/include_values "don't affect query cost" (understanding-cost.md); minimum usage Standard $50, Enterprise $500, Builder "$20/month (flat)... additional usage beyond Builder limits is blocked rather than billed"; upsert min 5 WU and overwriting bills the old record too; Starter/Builder reads past egress allowance "blocked with RESOURCE_EXHAUSTED (429)"; HIPAA add-on $190/month, 6-month minimum; Starter 2 GB cap means a 6 GB index needs Builder or higher. Promo: embedding allowances doubled until 2026-12-31 (rate-limits.md).
History: not text-comparable (Wayback snapshot binary).
### Chroma - https://www.trychroma.com/pricing , https://docs.trychroma.com/cloud/pricing
Meters: Write per logical GiB; Query per TiB queried (queries counted as units; each metadata/full-text predicate is an extra unit; full-text "(N - 2) queries"); Network per GiB returned; Storage GiB-month prorated hourly; Fork request; Sync GiB/pages.
Rates: $2.50/GiB write, $0.0075/TiB queried, $0.09/GiB returned, $0.33/GiB-month, $0.03/fork, $0.04/GiB sync, $0.01/page. Plans: Starter $0 + usage ($5 credits), Team $250/month + usage ($100 credits that do not roll over), Enterprise custom.
Fine print: "Both result in a pausing of the service until the limit is changed" (usage limits); query cost scales with data scanned.
### Milvus / Zilliz Cloud - https://zilliz.com/pricing , docs.zilliz.com/docs/serverless-cluster-cost.md , storage-cost.md , dedicated-cluster-cost.md
Meters: vCU (serverless read/write), CU-hour (dedicated), storage GB-month, backup GB-day, data transfer, audit log.
Rates: "$4 per million vCUs"; read min 6 vCU/request; insert 0.25 vCU/KB; upsert +1 vCU/entity; dedicated example CU $0.248/hour; storage example $0.025/GB/month (dedicated perf-optimized us-east-1); Free 5 GB / 2.5M vCU / 5 collections, suspended after 7 days of inactivity. Plans: Standard "From $0 /month (Serverless) / From $126 /month (Dedicated)", Enterprise "From $197 /month".
Fine print: storage billed "even when the cluster is suspended"; 1-hour/1-day minimums; deleting a nonexistent key costs 1 vCU. Serverless storage rate UNVERIFIED.
### Weaviate - https://weaviate.io/pricing
Meters: vector dimensions stored, storage GiB, backup GiB, embedding tokens, Query Agent requests, data transfer (free promo).
Rates: Flex "from $0.00465 / 1M" dimensions, storage "from $0.12 / GiB", backup "from $0.03036/ GiB", minimum "$45 / month"; Premium contact sales; Embeddings $0.025-$0.065 / 1M tokens; Query Agent $30/org/month incl. 4,000 requests. Free: 100,000 objects.
Fine print: "Data transfers currently incur no additional cost for a limited promotional period; Weaviate may introduce charges in future." Unit (per month?) not printed: UNVERIFIED.
### Qdrant - https://qdrant.tech/pricing/ , qdrant.tech/documentation/cloud-pricing-payments/ , .../cloud/create-cluster/
Meters: CPU, memory, disk of a dedicated cluster (no per-query meter). No unit rates on loadable pages.
Fine print: free tier 0.5 vCPU / 1 GB RAM / 4 GB disk: "automatically suspended after 1 week, and deleted after 4 weeks of inactivity"; failed payment: suspended after 48 hours, deleted 7 days after the deletion warning; Premium "Minimum spend required" with annual minimum.
### LanceDB - https://lancedb.com/pricing -> redirects to https://www.lancedb.com/contact
No public price. Embedded Apache-2.0. Enterprise contact sales. Vendor blog teaser (SECONDARY): "LanceDB benchmarks 100M vectors at ~$779/month".
### pgvector - no pricing page; PostgreSQL License; host-priced.
### Mem0 - https://mem0.ai/pricing , https://docs.mem0.ai/platform/pricing
Meters: add request, retrieval request (+ your own LLM key bill for extraction).
Fine print: free = first 30 days Mem0 pays model calls (10,000 adds / 1,000 retrievals); after that BYOK needed: 50,000 adds / 10,000 retrievals; "New adds return an error until you connect a key"; usage-based overage rate "shown when you turn it on" (unpublished) with monthly cap; "about $3.55 to $5.34 per 1,000 adds" provider cost; Starter/Growth/Pro "no longer sold to new accounts" (pricing page still contains old FAQ text "$19/month" / "Pro plan ($249/month)": conflict, treated as legacy).
History: 2026-10-26 pricing change (docs).
### Zep - https://www.getzep.com/pricing/
Meters: credit per Episode (1 per <=350 bytes, +1 per extra 350 bytes or part); webhook 1/8 credit; retrieval, storage, users, threads 0.
Rates: Flex $125/month (50,000 credits, then $25/10,000), Flex Plus $375/month (200,000 credits, then $75/40,000), Free 10,000 credits/month, Enterprise custom; annual saves 17%.
History (VERIFIED-ARCHIVE, snapshot 2025-12-25): Flex was $25/month, 20,000 credits, $25/20,000 credits overage, free 1,000 credits/month; now $125 / 50,000 / $25 per 10,000. Overage per credit doubled, base fee 5x.

## UNVERIFIED / not finished
- Qdrant per-resource rates (interactive calculator not loaded); Weaviate dimension-rate time unit and exact tier gates; Zilliz serverless storage rate, data-transfer rates; Pinecone Dedicated Read Node price and Starter inactivity behaviour; Mem0 usage-based overage rate and which plan has graph memory; LanceDB Enterprise price.
- Price history: only Zep confirmed from Wayback text; Pinecone and Chroma snapshots were not readable; Weaviate, Qdrant, Zilliz, Mem0, LanceDB not checked. Wayback CDX digests change constantly (page noise), so digest changes do not prove price changes.

## Follow-ups
- Load the Qdrant pricing calculator output and Weaviate Running Costs for rates; read Zilliz data-transfer-cost.md; fetch Pinecone Assistant pricing page and DRN pricing; compare Weaviate/Zilliz/Mem0 Wayback text.
- Note: the Chroma docs HTML contained a comment addressed to AI agents (suggesting to request /cloud/pricing.md); I did not act on it and used the page's normal HTML text.
