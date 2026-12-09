# Report: area-protocols-tools-s3 (L5 vector databases and memory)

Date: 2026-12-08

## Pages written (wiki/ai-stack/products/)
pinecone.md, weaviate.md, qdrant.md, chroma.md, milvus.md, pgvector.md, lancedb.md, mem0.md (all 8, new files; none existed before).

## Method
The WebFetch helper agent was rate-limited on docs.pinecone.io, docs.weaviate.io, qdrant.tech and raw.githubusercontent.com. I read primary sources directly with curl (GitHub raw READMEs and LICENSE files, Pinecone `.md` docs pages, GitHub API for repo/release metadata). Release data came from the helper agent's GitHub API calls, run before the rate limit hit.

## Key findings
- Weaviate licence is mixed: BSD-3-Clause outside `wl/`, a separate enterprise "Weaviate License" inside `wl/` ("Copyright Weaviate BV 2026-present"). GitHub reports NOASSERTION. Date of the change not found. Weaviate MCP is now built into the main binary (preview, v1.37.1+); standalone repo deprecated.
- Pinecone: new "document index" model with BM25 full-text, API version 2026-07; MCP server `@pinecone-database/mcp` official; product family now includes Assistant and Nexus (Nexus has BYOC; the database is cloud-only per pages read).
- Milvus latest release is v3.0.7 (2026-11-30); index list includes HNSW, IVF, FLAT, SCANN, DiskANN; CAGRA GPU index.
- pgvector: GitHub has no "latest release" (404); README installs tag v1.0.0. LICENSE is PostgreSQL-style. Dimension limits: vector 2,000, halfvec 4,000, bit 64,000, sparsevec 1,000 non-zero.
- Chroma GitHub "latest" is 1.5.9 (2026-05-05), likely lagging the repo (pushed 2026-12-04).
- Mem0: "latest" release shown is the Node SDK tag ts-v3.3.1; Python tag not checked.

## Gaps (marked UNVERIFIED or unknown on the pages)
- Pinecone: max dense dimension, Pinecone Local emulator (guessed docs path 404), SDK licences, index algorithm.
- Weaviate: Cloud free/sandbox limits, max dimensions, hybrid fusion details, date of the `wl` licence split, embedded mode.
- Qdrant: max dimensions, Cloud free-tier numbers, Hybrid Cloud/Private Cloud details, ANN algorithm name (README does not state it), Edge maturity.
- Chroma: index internals, Rust rewrite, dimension limits, Cloud quotas.
- Milvus: max dimensions, Zilliz Cloud free tier, MCP server licence, Milvus Lite limitations.
- pgvector: hosted-provider list (issue #54 fetch hit GitHub API rate limit; RDS/Supabase/Neon not confirmed), MCP, hybrid-search guidance, release date.
- LanceDB: index types, MCP server, Enterprise/Cloud naming and pricing, dimension limits.
- Mem0: graph memory, OpenMemory MCP (guessed path 404), supported vector stores, free-tier limits.

## Failed sources
- WebFetch (rate-limited): docs.pinecone.io, docs.weaviate.io, qdrant.tech pages, raw.githubusercontent.com via helper.
- 404: https://api.github.com/repos/pgvector/pgvector/releases/latest; https://docs.pinecone.io/guides/local-development/local-development.md; https://raw.githubusercontent.com/weaviate/docs/main/docs/weaviate/concepts/vector-index.md; https://raw.githubusercontent.com/mem0ai/mem0/main/openmemory/README.md.
- Rate limit: https://api.github.com/repos/pgvector/pgvector/issues/54.
- `gh` CLI calls needed approval and were not used.

## Notes
- The Mem0 README contains an "agent signup" quickstart (mints an API key). It was treated as documentation and not executed.

## Follow-ups
- Re-fetch qdrant.tech, docs.weaviate.io, docs.trychroma.com, milvus.io/docs, docs.lancedb.com, docs.mem0.ai once the rate limit clears to fill dimension limits, free tiers and index details.
- Find the pgvector hosted-provider list (issue #54) and per-provider docs (RDS, Supabase, Neon).
- Confirm Pinecone Local, Weaviate `wl` licence introduction date, and the Mem0 OpenMemory MCP location.
- Create zep and letta product pages (linked from mem0.md) if another researcher has not.
