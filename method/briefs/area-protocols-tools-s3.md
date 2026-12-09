# Researcher brief: area-protocols-tools-s3 (L5 vector databases and memory)

You are researcher area-protocols-tools-s3 for the AI Stack wiki (a new section of wiki.verdantbloom.bar at
/ai-stack/), area area-protocols-tools. Working dir: <workdir>. Today is 2026-12-08.
Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly in the format of
context/page-format.md (read it and context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products`
first and extend an existing file instead of duplicating.

Rules: do the work yourself (no Task tool, no background agents, no spawning). One plain command per Bash call
(no `;`, `&&`, pipes). Write only inside wiki/ai-stack/ and reports/. Primary sources first (vendor docs, GitHub
repos/READMEs, LICENSE files). Every claim gets a source URL + access date 2026-12-08 and an evidence level:
VERIFIED (read in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc),
UNVERIFIED (source failed/404; never conclude "not supported" from a failed fetch). Never invent a product,
feature, version, price or date; write "unknown". No marketing adjectives. Compare only within one layer.

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license,
maturity, vendor); first paragraph says what it is, who runs it (operated_by), and what it is NOT; a "Where it
sits" block; a Capabilities table of 5-9 rows (capability | detail | evidence | source), each with evidence level
and source URL + access date; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first).
Maturity carries a date and source (e.g. latest release tag + date from GitHub releases). Check the CURRENT name,
owner and status as of December 2026; say so on the page, keep the slug.

All items are layer: L5, role: supporting-service. operated_by: provider-managed | self-hosted | local | hybrid.
Open source + cloud of the same thing (Qdrant vs Qdrant Cloud, Weaviate vs Weaviate Cloud, Milvus vs Zilliz
Cloud, Chroma vs Chroma Cloud, LanceDB OSS vs LanceDB Cloud/Enterprise, Mem0 OSS vs Mem0 Platform) = ONE page,
operated_by: hybrid, say which parts are which and their licences. Pinecone is cloud-only (verify; note
Pinecone Local emulator if documented).
In every Capabilities table cover: deployment modes (embedded / server / managed cloud), index types (HNSW, IVF,
DiskANN, etc.), hybrid/keyword search, filtering, licence (exact SPDX; note any licence changes with date),
MCP server available? (official or not, with source), key limits (max dimensions, free tier) with source.

Items (work in this order):
1. pinecone | Pinecone | L5 | [] | serverless architecture, cloud-only, integrated embedding/rerank (hosted
   models), Pinecone Assistant, MCP server | https://docs.pinecone.io
2. weaviate | Weaviate | L5 | [] | BSD-3-Clause?, modules/vectorizers, Weaviate Cloud, MCP | https://docs.weaviate.io ,
   https://github.com/weaviate/weaviate
3. qdrant | Qdrant | L5 | [] | Rust, Apache-2.0, Qdrant Cloud / Hybrid Cloud, Qdrant Edge?, MCP server
   (mcp-server-qdrant) | https://qdrant.tech/documentation , https://github.com/qdrant/qdrant
4. chroma | Chroma | L5 | [] | embedded (in-process) and client/server modes, Rust rewrite, Chroma Cloud,
   Apache-2.0 | https://docs.trychroma.com , https://github.com/chroma-core/chroma
5. milvus | Milvus | L5 | [] | LF AI & Data project, Milvus Lite / standalone / distributed, Zilliz Cloud,
   GPU index (CAGRA) | https://milvus.io/docs , https://github.com/milvus-io/milvus
6. pgvector | pgvector | L5 | [] | Postgres extension (runs inside PostgreSQL; not a separate server), HNSW and
   IVFFlat, halfvec/sparsevec, dimension limits, managed availability (RDS, Supabase, Neon...) with sources,
   licence (PostgreSQL licence) | https://github.com/pgvector/pgvector
7. lancedb | LanceDB | L5 | [] | embedded, Lance columnar format, LanceDB Cloud/Enterprise, Apache-2.0 |
   https://lancedb.github.io/lancedb/ or https://docs.lancedb.com , https://github.com/lancedb/lancedb
8. mem0 | Mem0 | L5 | [] | memory layer for agents (not a vector DB itself; it uses one), OSS (Apache-2.0?) vs Mem0
   Platform, OpenMemory MCP, graph memory | https://docs.mem0.ai , https://github.com/mem0ai/mem0

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to the slugs listed here or pages you wrote; everything else plain text.
Layer slugs: l3-orchestration-framework, l4-protocols, l5-tools-services, l13-driver-os-container.
Product slugs you may link: pinecone, weaviate, qdrant, chroma, milvus, pgvector, lancedb, mem0, zep, mcp,
langchain, llamaindex, haystack, langgraph, letta, crewai, docker, kubernetes.

Write each page as soon as you have enough for it, then go to the next; do not hold pages back to the end. Budget
is tight (cap $3.5): at most ~6 fetches per item. Finish with reports/area-protocols-tools-s3.md (pages written,
sources that failed, gaps). Your final reply: the report text.
