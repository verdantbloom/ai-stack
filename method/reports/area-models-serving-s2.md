# Report: area-models-serving-s2

Pages written (wiki/ai-stack/products/): openrouter, litellm, portkey, cloudflare-ai-gateway, together-ai, fireworks-ai, groqcloud, cerebras-inference. Used the web-fetch helper as a stand-in for WebFetch (no other sub-agents).

Sources that failed: docs.litellm.ai (rate limit), portkey.ai docs/blog (rate limit), Cerebras pricing (redirect to cerebras.ai/pricing, not followed). Cloudflare, Fireworks, Groq, Cerebras initially rate-limited, succeeded on retry.

Gaps:
- Portkey: acquisition status in 2026 unknown; README counts inconsistent; release year for v1.15.2 ("12 Jan") not shown.
- LiteLLM: release v1.112.3 "07 Dec" year not shown; proxy docs, fallbacks, caching unread; enterprise features unlisted.
- OpenRouter: observability/broadcast, self-hosting not stated in pages read.
- Cloudflare: BYOK, guardrails, pricing, logging detail unread; Anthropic shape unverified.
- Together: batch, fine-tuning pages unread. Fireworks: FireAttention, Anthropic compat, logging unread; batch appears paused.
- Groq: LPU and Cerebras WSE hardware not stated in docs read (noted as background in pages); Groq 2026 status after Dec 2025 post unknown (Groq page says independent; newsroom banner hints at a later CEO change, unverified). Cerebras pricing/caching unread.
- Several model names in docs (e.g. GLM-5.3, Kimi-K3.1-Pro) are reproduced as reported by the fetcher, not independently checked.

Follow-ups: re-read LiteLLM proxy docs, Portkey blog, Cloudflare pricing/BYOK, Fireworks batch migration guide; check Groq 2026 news.
