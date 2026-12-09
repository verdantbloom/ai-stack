# Report: area-models-serving-s5

## Pages written (wiki/ai-stack/products/)
hugging-face-hub, claude-models, gpt-models, gemini-models, gemma, llama-models, mistral-models, qwen, deepseek-models (9 of 9).

## Sources checked (all fetched 2026-12-08 with curl)
Claude models overview; HF Hub docs index, models-the-hub, models-gated (via hub-docs GitHub source), xet index; OpenAI models.md and gpt-oss README; Gemini models page and gemini-4-carbon page; Gemma docs, Gemma 4 overview, Gemma 4 license; llama.com and llama-models README, HF API listings for meta-llama and Muse; Mistral models page, HF API listings; QwenLM GitHub org, Qwen4 README, HF API for Qwen4-35B-A3B; DeepSeek API docs and pricing page, HF API listing.

## Failed sources
- raw.githubusercontent hub-docs storage-backends.md: 404 (used the HTML Xet page instead).
- docs.mistral.ai/models/mistral-large-4-26-10 and /models/model-cards/...: 404.
- OpenAI per-model page (gpt-6.2-astra.md) returned an HTML shell, not content.

## Gaps
- GPT: exact API model ids, context windows, prices unknown.
- Hub: model-card format, safetensors default, Xet details not verified.
- Claude: deprecations page not read; Mythos access terms unknown.
- Gemma: context windows, memory sizes, whether the old Prohibited Use policy still applies to Gemma 4.
- Llama: Meta's 2026 open-weight policy not found; Llama 4 is the latest Llama-branded model seen; Muse Spark Open licence text unread.
- Mistral: licence of Large 4 ("other"), context/pricing, per-model open vs API-only.
- Qwen: Qwen4-Max API-only unconfirmed; licences of other Qwen repos.
- DeepSeek: parameter counts, local-run sizes.

## Follow-ups
- Add pages: deepseek-api (L7), qwencloud (L7), meta-model-api (L7), muse-spark-open (L9 family?).
- Read Gemma 4 model card and Llama/Muse licence texts.
- Wikilinks to pages written by other researchers (anthropic-api, openai-api etc.) are unchecked.
- reports/txt.py is a helper (HTML to text) I left in reports/.
