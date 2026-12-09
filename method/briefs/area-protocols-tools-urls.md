# URL checker brief: area-protocols-tools-urls

You are the URL checker for area area-protocols-tools of the AI Stack wiki. Working dir:
<workdir>. Today is 2026-12-08. Do the work yourself (no Task tool, no agents, no spawning).
One plain command per Bash call (no `;`, `&&`, pipes). You must NOT edit any wiki page. You may write only
reports/area-protocols-tools-urls.md and a helper script reports/area-protocols-tools-urlcheck.py.

Files to check (all in wiki/ai-stack/products/):
mcp.md a2a.md ag-ui.md agent-client-protocol.md openapi.md function-calling.md openai-compatible-api.md
otel-genai.md agentic-commerce-protocol.md e2b.md daytona.md browserbase.md playwright-mcp.md browser-use.md
firecrawl.md tavily.md exa.md brave-search-api.md pinecone.md weaviate.md qdrant.md chroma.md milvus.md
pgvector.md lancedb.md mem0.md zep.md langsmith.md langfuse.md arize-phoenix.md braintrust.md composio.md
promptfoo.md
Also: wiki/ai-stack/layers/l4-protocols.md, wiki/ai-stack/layers/l5-tools-services.md and every file in
wiki/ai-stack/compare/ named agent-protocols.md, vector-databases.md, code-sandboxes.md,
agent-observability.md, web-search-apis.md (if present).

Method: write a python3 script reports/area-protocols-tools-urlcheck.py that, using only the standard library
(urllib.request), extracts every http(s) URL from those files (regex `https?://[^\s|)<>"'\]]+`, strip trailing
`.,;:`), de-duplicates them, and requests each with a GET, User-Agent "Mozilla/5.0", timeout 15 s, following
redirects; record the final HTTP status (HTTPError code, or "ERR <reason>" on network errors). Skip URLs that
contain a placeholder such as `<` or `{`. Run it with `python3 -I reports/area-protocols-tools-urlcheck.py`.
Bash timeout 600000.

Output reports/area-protocols-tools-urls.md: a header with the date and counts (total URLs, 200 OK, non-200),
then a table of every non-200 URL: file(s) | URL | code. Mark 401/403/429 as "unchecked (bot-blocked or auth)",
not dead. List 404/410/5xx/ERR as "dead or failing". Your final reply: the report text.
