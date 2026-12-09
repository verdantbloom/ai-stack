# URL check: area-platforms-urls

**Summary:** 31 files checked (29 product pages + 0 compare pages; the two compare files `compare/managed-agent-platforms.md` and `compare/hyperscaler-agent-runtimes.md` do not exist). 123 unique URLs. 112 returned 200. 11 did not.

Access date: 2026-12-08. Method: urllib GET, `User-Agent: Mozilla/5.0`, 15 s timeout, redirects followed. 403 results were retried once with curl (same UA, `-L`); all six still returned 403.

## Non-200 results

| file | URL | code | class |
|---|---|---|---|
| products/agentforce.md | https://developer.salesforce.com/docs/ai/agentforce/guide | 403 (curl 403) | UNCHECKED |
| products/agentforce.md | https://developer.salesforce.com/docs/ai/agentforce/guide/agent-api.html | 403 (curl 403) | UNCHECKED |
| products/agentforce.md | https://developer.salesforce.com/docs/ai/agentforce/guide/agent-api-get-started.html | 403 (curl 403) | UNCHECKED |
| products/agentforce.md | https://developer.salesforce.com/docs/ai/agentforce/guide/agent-api-considerations.html | 403 (curl 403) | UNCHECKED |
| products/gemini-enterprise.md | https://techcrunch.com/?p=3055780 | 403 (curl 403) | UNCHECKED |
| products/google-jules.md | https://jules.googleapis.com/v1alpha/sources | 401 | UNCHECKED |
| products/inngest.md | https://www.inngest.com/docs/llms.txt | 404 | DEAD |
| products/langgraph-platform.md | https://www.langchain.com/blog/langgraph-platform-is-now-langsmith-deployment | 404 | DEAD |
| products/mistral-agents-api.md | https://docs.mistral.ai/agents/agents_introduction/ | 404 | DEAD |
| products/servicenow-ai-agents.md | https://www.servicenow.com/products/ai-agents.html | TimeoutError | OTHER |
| products/snowflake-cortex-agents.md | https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf | 403 (curl 403) | UNCHECKED |

## Classification counts
- DEAD (404/410, DNS): 3
- UNCHECKED (403/429/401, bot-blocking or login): 7
- OTHER (5xx, timeout): 1

## Notes
- The Salesforce 403s are on the same host and are probably bot-blocking; a browser check would settle it. They are not confirmed dead.
- `google-jules.md`: the 401 is an API endpoint that needs auth, so the URL is expected to refuse anonymous GETs. It is probably a reference to an API, not a broken link.
- The three 404s (Inngest `llms.txt`, LangChain blog post, Mistral agents intro) are most likely moved or renamed pages. Each product page should be checked for a replacement URL; I did not change any page.

## Gaps
- The two `compare/` files listed in the brief do not exist, so nothing was checked there.
- No page was edited.

## Follow-ups
- Fix or replace the 3 DEAD URLs (inngest, langgraph-platform, mistral-agents-api).
- Re-check the ServiceNow URL (timeout) on another run.
- Consider whether the Salesforce, Snowflake PDF, and TechCrunch links need a manual browser check.
