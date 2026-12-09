# Researcher brief: area-models-serving-s5 (Hugging Face Hub and model families, L9)

You are researcher area-models-serving-s5 for the AI Stack wiki, area area-models-serving. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (no sub-agents, no Task tool). One plain command per Bash call (no `;`, `&&`, pipes).
Write only inside wiki/ai-stack/ and reports/. Primary sources first (the vendor's own models page, model cards,
licence texts). Every claim gets a source URL and access date 2026-12-08, marked VERIFIED, SECONDARY or MARKETING.
A failed/404 source = UNVERIFIED. Never invent a product, model id, version or date; write "unknown". Model versions
moved a lot in 2026: DO NOT rely on memory for the current generation, read the vendor's models page today and cite
it. Benchmarks only from the vendor's own source and marked MARKETING. No secrets.

## Items (slug | product | layer | also_layers | pin down | start URLs)
1. hugging-face-hub | Hugging Face Hub | L9 | [] | model/dataset distribution (git + Xet storage), model cards,
   gated models, safetensors default; Inference Providers is a separate L7 page (hf-inference-providers) |
   https://huggingface.co/docs/hub/index
2. claude-models | Claude models (Anthropic) | L9 | [] | API-only (no weights); current generation + model ids
   as of Dec 2026, context window, deprecations | https://docs.claude.com/en/docs/about-claude/models/overview
3. gpt-models | GPT models (OpenAI), incl. gpt-oss open-weight | L9 | [] | current API generation + ids; gpt-oss
   (Apache-2.0 open weights) | https://platform.openai.com/docs/models , https://github.com/openai/gpt-oss
4. gemini-models | Gemini models (Google) | L9 | [] | API-only; current generation + ids; Gemma is separate |
   https://ai.google.dev/gemini-api/docs/models
5. gemma | Gemma (Google open-weight) | L9 | [] | current generation (Gemma 3 / 3n / 4? verify), Gemma terms of use
   licence | https://ai.google.dev/gemma/docs
6. llama-models | Llama models (Meta) | L9 | [] | current generation (Llama 4? anything newer? verify), Llama
   community licence, status of Meta's open-weight policy in 2026 (cite) | https://www.llama.com/ , https://github.com/meta-llama/llama-models
7. mistral-models | Mistral models | L9 | [] | open-weight (Apache-2.0) vs proprietary/research-licence models;
   current lineup | https://docs.mistral.ai/getting-started/models/
8. qwen | Qwen (Alibaba) | L9 | [] | current generation (Qwen3 / Qwen3.5 / ...? verify), licences (Apache-2.0 vs
   Qwen licence), API-only Max models | https://github.com/QwenLM , https://qwen.ai/
9. deepseek-models | DeepSeek models | L9 | [] | current generation (V3.x / R-series / V4? verify), MIT licence,
   DeepSeek API is plain text | https://api-docs.deepseek.com/ , https://huggingface.co/deepseek-ai

## Per page
350-500 words (keep near the lower bound); frontmatter with all 8 keys (title, layer, also_layers, role,
operated_by, license, maturity, vendor). Families: role model; operated_by provider-managed (API-only) or hybrid
(open weights: run anywhere); license proprietary / open-weight (name the licence). Hub: role supporting-service?
no: role model, operated_by provider-managed. First paragraph: what it is, who makes it, what it is NOT (the
family is not the API that serves it: Claude models vs Anthropic API). "Where it sits" block (Served by: L7/L8
links). Capabilities table 5-9 rows (capability | detail | evidence | source URL + 2026-12-08): current generation
and model ids, sizes / context window, modalities, licence, where served (APIs, clouds, engines), open weights?.
"Limits and gotchas" (licence restrictions, deprecations); "Run it locally?"; "Sources" (3-6 URLs, primary first).
Maturity with date + source.

## Links
Wikilinks only like [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l1-application, l7-model-api-gateway, l8-inference-server, l9-model-artifact.
Slugs you may link: your 9 slugs; L7: anthropic-api, openai-api, gemini-api, mistral-api, vertex-ai,
amazon-bedrock, azure-ai-foundry-models, hf-inference-providers, openrouter, together-ai, fireworks-ai, groqcloud;
L8: vllm, sglang, llama-cpp, ollama, mlx-lm; L9: safetensors, gguf, quantization-formats, lora-adapters; L1:
claude-apps, chatgpt, gemini-app. Anything else = plain text.

Budget is tight (cap $3.5): at most ~5 fetches per product. Write each page as soon as you have enough, in list
order. Finish with reports/area-models-serving-s5.md (pages written, sources that failed, gaps). Your final reply
is the report text.
