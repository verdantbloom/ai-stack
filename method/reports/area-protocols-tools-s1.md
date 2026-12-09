# Report: area-protocols-tools-s1 (L4 protocols), 2026-12-08

## Pages written (wiki/ai-stack/products/)
mcp, a2a, ag-ui, agent-client-protocol, openapi, function-calling, openai-compatible-api, otel-genai.

## Key findings
- MCP: latest spec revision 2026-07-28 (removes sessions/initialize); AAIF donation 2025-12-09 (SECONDARY, search results).
- A2A: spec 1.0.0 (2026-03-12), v1.0.1 release; AAIF Growth Stage project 2026-08-27; IBM Agent Communication Protocol merger SECONDARY.
- OpenAPI: OAS 3.2.1, 10 Sep 2026.
- OTel GenAI: moved to separate repo (v1.42.0); Development status (SECONDARY).

## Sources that failed / gaps
- docs.ag-ui.com (rate-limited): AG-UI auth model unknown, events from README only.
- platform.claude.com and ai.google.dev (rate-limited): Anthropic and Gemini function-calling rows are SECONDARY (search summaries only); Gemini strict flag unknown.
- github.com/ollama/ollama docs/openai.md: 404, Ollama unverified. SGLang not checked.
- opentelemetry.io gen-ai pages: HTTP 500; Datadog and LangSmith support not checked; OTEL_SEMCONV_STABILITY_OPT_IN value not confirmed.
- ACP: formal steward unknown (governance page not read); affiliations inferred from email domains.
- MCP: governance page does not mention AAIF; per-SDK licences not checked; AAIF page itself not read in full.
- Implemented-by lists on a2a/ag-ui/openapi use some registry slugs whose own adoption is not confirmed on these pages (flagged on pages).
- Web fetches were done via the web-fetch helper agent (no direct WebFetch tool); no other agents used.

## Follow-ups
- Re-fetch Anthropic/Gemini/OpenTelemetry docs when rate limits clear; upgrade SECONDARY to VERIFIED.
- Read Open Responses governance and Chat Completions tool shape.
- Verify Ollama and SGLang OpenAI-compat; check Datadog/LangSmith GenAI semconv support.
