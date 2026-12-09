# URL check: area-frameworks-urls

Unique URLs checked: 169 (GET, User-Agent Mozilla/5.0, 15 s timeout, redirects followed) across the 30 files in the brief.

Non-200 results:

| file | url | code | verdict |
|---|---|---|---|
| products/flowise.md | https://newsroom.workday.com/2025-08-14-Workday-Acquires-Flowise | 404 | dead |
| products/vercel-ai-sdk.md | https://ai-sdk.dev/llms.txt | ERR TimeoutError | unchecked (timeout) |
| products/llama-stack.md | http://localhost:8321/v1 | ERR URLError | other (local endpoint, not a public source; not a citation to verify) |
| products/pydantic-ai.md | https://.../mcp' | ERR UnicodeEncodeError | other (placeholder text in a code sample, not a real URL; no source to check) |

Notes:
- The Workday newsroom link returned a plain 404 and should be replaced or re-sourced (the claim it backs is SECONDARY at best).
- The ai-sdk.dev timeout could be transient; re-check before marking it dead or live.
- The localhost and `https://.../mcp'` entries are extraction artifacts or examples, not citations. Consider rewriting them so the regex does not pick them up as sources.
- No 403, 429 or GitHub API rate-limit responses were seen, so nothing is listed as unchecked for rate limits.
- No wiki pages were edited.
