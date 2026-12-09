# URL check: area-protocols-tools

Date: 2026-12-08

Files checked: 40 (products: 33, layers: l4/l5, compare: 5 present)

- Total unique URLs: 213
- 200 OK: 190
- Non-200: 23

Method: stdlib urllib GET, User-Agent Mozilla/5.0, 15 s timeout, redirects followed; final status recorded. 401/403/429 = unchecked (bot-blocked or auth), not dead. 404/410/5xx/ERR = dead or failing.

## Non-200 URLs

| file(s) | URL | code | status |
|---|---|---|---|
| wiki/ai-stack/products/milvus.md | http://localhost:19530 | ERR [Errno 111] Connection refused | local example URL (not public; not a dead link) |
| wiki/ai-stack/products/langfuse.md | http://localhost:3000/api/public/otel | ERR [Errno 111] Connection refused | local example URL (not public; not a dead link) |
| wiki/ai-stack/products/arize-phoenix.md | http://localhost:6006/mcp | ERR [Errno 111] Connection refused | local example URL (not public; not a dead link) |
| wiki/ai-stack/products/qdrant.md | http://localhost:6333 | ERR [Errno 111] Connection refused | local example URL (not public; not a dead link) |
| wiki/ai-stack/products/chroma.md | https://api.github.com/repos/chroma-core/chroma/releases/latest | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/lancedb.md | https://api.github.com/repos/lancedb/lancedb | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/lancedb.md | https://api.github.com/repos/lancedb/lancedb/releases/latest | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/mem0.md | https://api.github.com/repos/mem0ai/mem0 | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/mem0.md | https://api.github.com/repos/mem0ai/mem0/releases/latest | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/playwright-mcp.md | https://api.github.com/repos/microsoft/playwright-mcp/releases/latest | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/milvus.md | https://api.github.com/repos/milvus-io/milvus/releases/latest | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/pgvector.md | https://api.github.com/repos/pgvector/pgvector | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/qdrant.md | https://api.github.com/repos/qdrant/mcp-server-qdrant | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/qdrant.md | https://api.github.com/repos/qdrant/qdrant | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/qdrant.md | https://api.github.com/repos/qdrant/qdrant/releases/latest | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/weaviate.md | https://api.github.com/repos/weaviate/weaviate | 403 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/langsmith.md | https://api.smith.langchain.com/otel | 401 | unchecked (bot-blocked or auth) |
| wiki/ai-stack/products/openai-compatible-api.md | https://github.com/ollama/ollama/blob/main/docs/openai.md | 404 | dead or failing |
| wiki/ai-stack/products/zep.md | https://help.getzep.com/ce-deprecation-notice | 404 | dead or failing |
| wiki/ai-stack/products/browserbase.md | https://mcp.browserbase.com/mcp | 400 | other (review) |
| wiki/ai-stack/products/exa.md | https://mcp.exa.ai/mcp | 405 | other (review) |
| wiki/ai-stack/products/tavily.md | https://mcp.tavily.com/mcp/ | 405 | other (review) |
| wiki/ai-stack/products/promptfoo.md | https://techcrunch.com/2026/03/09/openai-acquires-promptfoo-to-secure-its-ai-agents/ | 403 | unchecked (bot-blocked or auth) |

## Notes

- Dead or failing (2, need a page fix or a replacement source): `github.com/ollama/ollama/blob/main/docs/openai.md` (openai-compatible-api.md) and `help.getzep.com/ce-deprecation-notice` (zep.md).
- Not in the brief's categories, so marked "other (review)": 400 on `mcp.browserbase.com/mcp`, 405 on `mcp.exa.ai/mcp` and `mcp.tavily.com/mcp/`. These are MCP endpoints that reject a plain GET; they likely exist, but this check cannot confirm that.
- Localhost URLs (milvus, langfuse, arize-phoenix, qdrant) are local example addresses, not public links; the refused connection is expected.
- 401 on `api.smith.langchain.com/otel` (langsmith.md) is an auth-gated endpoint, not a dead link.
- All 403s on `api.github.com` are GitHub API rate/bot blocks for unauthenticated clients; the repo pages themselves were not checked by this script.
- Checker tweak: the URL regex from the brief also captured trailing Markdown backticks, which produced false ERRs. The script strips trailing backticks and `*`. Otherwise the method is as briefed.
- No wiki page was edited.
