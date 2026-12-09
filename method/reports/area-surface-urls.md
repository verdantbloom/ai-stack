# URL check: area-surface-urls

Checked on 2026-12-08 with `reports/area-surface-urlcheck.py` (urllib GET, User-Agent `Mozilla/5.0`, 15 s timeout, redirects followed, 8 threads). Files: 31 (from `reports/area-surface-files.txt`).

- Total unique URLs checked: **176**
- HTTP 200: **172**
- Non-200: **4** (4 file/URL pairs)
- Dead (404/410/DNS): **0**

## Non-200 results

| file | URL | code | class |
|---|---|---|---|
| wiki/ai-stack/products/windsurf.md | https://www.techcrunch.com/2025/07/14/cognition-maker-of-the-ai-coding-agent-devin-acquires-windsurf/ | 403 | bot-block/unchecked |
| wiki/ai-stack/products/grok.md | https://x.ai | 403 | bot-block/unchecked |
| wiki/ai-stack/products/grok.md | https://x.ai/grok | 403 | bot-block/unchecked |
| wiki/ai-stack/products/jan.md | http://127.0.0.1:1337/v1 | URLError:ConnectionRefusedError | other |

## Notes

- The 403s are status codes only; the check did not determine whether the pages exist or what they contain.
- `http://127.0.0.1:1337/v1` is a localhost endpoint (a local server, not a public page). Connection refused means nothing was listening on this machine when checked. It is not evidence the URL is dead on the public web.
- No 404, 410, or DNS-failure results. No 5xx or timeouts.
- Helper script: `reports/area-surface-urlcheck.py`. Exception results are written as `ExceptionName` or `URLError:ReasonName`.
- No wiki pages were edited.

## Follow-ups

- Re-check the two x.ai URLs and the TechCrunch URL from a browser or with a different client to see if the 403 is only bot blocking.
- Decide whether `127.0.0.1:1337` in jan.md should stay as an example endpoint. If it stays, it probably needs no change.
