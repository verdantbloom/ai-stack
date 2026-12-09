# URL check: area-models-serving-urls

Checked 2026-12-08 with `python3 -I reports/area-models-serving-urlcheck.py` (GET, UA `Mozilla/5.0`, 15 s timeout, 16 workers).

- Files checked: 43 (all listed products present; `wiki/ai-stack/compare/` is empty, so the four compare pages named in the brief do not exist yet and were skipped).
- Unique URLs checked: 185.
- Non-200 results: 13 (rows below, one per file/URL pair; the checker reports per file, so a URL shared by two pages would appear twice).
- All other URLs returned 200 (final status after redirects).

## Non-200 results

| file | URL | code |
|---|---|---|
| products/litellm.md | http://0.0.0.0:4000 | ERR [Errno 111] Connection refused (localhost example, not a public link) |
| products/anthropic-api.md | https://api.anthropic.com | 404 (dead per rule; bare API root, see note) |
| products/cerebras-inference.md | https://api.cerebras.ai/v1 | 404 (dead per rule; bare API base, see note) |
| products/cloudflare-ai-gateway.md | https://api.cloudflare.com/client/v4/accounts/<id | 404 (template placeholder URL, see note) |
| products/fireworks-ai.md | https://api.fireworks.ai/inference/v1 | 404 (dead per rule; bare API base, see note) |
| products/groqcloud.md | https://api.groq.com/openai/v1 | 404 (dead per rule; bare API base, see note) |
| products/mistral-api.md | https://api.mistral.ai | 404 (dead per rule; bare API root, see note) |
| products/mistral-api.md | https://api.mistral.ai/openai/v1/chat/completions | 401 (endpoint exists, needs auth; not dead) |
| products/together-ai.md | https://api.together.ai/v1 | 404 (dead per rule; bare API base, see note) |
| products/ray-serve.md | https://docs.ray.io/en/master/serve/llm/overview.html | 404 (dead per rule; likely a moved docs page) |
| products/gemini-api.md | https://generativelanguage.googleapis.com/v1beta/openai/ | 404 (dead per rule; bare API base, see note) |
| products/openrouter.md | https://openrouter.ai/api | 404 (dead per rule; bare API base, see note) |
| products/hf-inference-providers.md | https://router.huggingface.co/v1 | 404 (dead per rule; bare API base, see note) |

No 403 or 429 responses were returned, so nothing is marked "unchecked (bot-blocking)".

## Notes

- Most 404s are API base URLs (`/v1`, `/api`, bare host) that answer a plain GET with 404 because there is no resource at that path. They are not necessarily dead; the check cannot tell them apart from genuinely removed links. Verify by hand or with an authenticated/POST request before editing the pages. Per the brief's rule they are reported as dead.
- `products/ray-serve.md` (docs.ray.io .../serve/llm/overview.html) is a real docs path that returned 404. It is the one 404 that looks like a true broken link; the page likely moved. Worth a fix.
- `products/cloudflare-ai-gateway.md` contains a template placeholder (`<id`, with a stray `<` and no closing `>`). The URL extraction cut at `>` only partly; the page text itself should be checked for the placeholder form.
- `products/mistral-api.md` 401 is an auth-gated API endpoint, not a dead link.
- `products/litellm.md` localhost URL is a local-server example, not a public reference.

## Gaps

- `wiki/ai-stack/compare/` is empty: inference-servers, model-gateways, model-formats and open-weight-model-families were not checked.
- The script was not edited and no wiki page was changed.

## Follow-ups

- Replace or fix the `docs.ray.io` link in ray-serve.md.
- Re-check the bare API base URLs with a request that a real client would make (e.g. a path such as `/v1/models`) so the rule "404 = dead" does not flag working endpoints.
- Once compare pages exist, re-run the checker; the script's compare list is already set.
