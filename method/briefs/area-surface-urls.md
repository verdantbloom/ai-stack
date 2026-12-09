# URL-checker brief: area-surface-urls

You are the URL checker area-surface-urls for the AI Stack wiki. Working dir: <workdir>.
Do the work yourself (no Task tool, no agents). One plain command per Bash call (no `;`, `&&`, pipes, `2>&1`).
You must NOT edit any wiki page. You write exactly two files: scripts/ is not allowed, so write your helper script to
reports/area-surface-urlcheck.py, and your result to reports/area-surface-urls.md.

## Files to check
Every file listed in reports/area-surface-files.txt (one relative path per line).

## Steps
1. Write reports/area-surface-urlcheck.py: a python3 script (standard library only) that reads
   reports/area-surface-files.txt, extracts every http(s) URL from each file (regex `https?://[^\s)|\]>"'` + "`" + `]+`,
   strip trailing `.,;:`), de-duplicates, and requests each URL with urllib (GET, header User-Agent "Mozilla/5.0",
   timeout 15 s, follow redirects). Record the final HTTP status code, or the exception name if it failed. Use a
   thread pool of 8. Print one line per non-200 result: `file<TAB>url<TAB>code`.
2. Run it: `python3 -I reports/area-surface-urlcheck.py` (Bash timeout 600000).
3. Write reports/area-surface-urls.md: total URLs checked, count of 200s, then a table of non-200 results
   (file, URL, code), with a column "class": dead (404, 410, DNS failure), bot-block/unchecked (401, 403, 429, 999,
   Cloudflare challenges), other (5xx, timeout). Do not guess about content; report codes only.
Final reply: the content of reports/area-surface-urls.md.
