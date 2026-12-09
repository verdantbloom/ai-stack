# Report: area-models-serving (L7 Model API / gateway, L8 Inference server, L9 Model artifact)

Date 2026-12-08. Spent about $3.0 of $9 (lead), plus 5 Sonnet researchers ($0.49-$1.04 each, $3.86 total) and 1 Haiku
URL checker ($0.01).

## Pages written
**Layer pages (3):** layers/l7-model-api-gateway.md, layers/l8-inference-server.md, layers/l9-model-artifact.md.
Each has a definition, belongs / does not belong, boundary tests, sub-kinds and filled comparison tables: L7 has 16
rows, L8 has 13 rows, L9 has a formats table (6 rows) and a families table (8 rows).

**Product pages (43/43 CORE, all with the 8 frontmatter keys):**
- L7 (16): anthropic-api, openai-api, gemini-api, mistral-api, vertex-ai, amazon-bedrock, azure-ai-foundry-models,
  hf-inference-providers, openrouter, litellm, portkey, cloudflare-ai-gateway, together-ai, fireworks-ai,
  groqcloud, cerebras-inference
- L8 (13): vllm, sglang, tgi, tensorrt-llm, triton-inference-server, nvidia-nim, nvidia-dynamo, kserve, ray-serve,
  llama-cpp, ollama, mlx-lm, localai
- L9 (14): gguf, safetensors, onnx, quantization-formats, lora-adapters, hugging-face-hub, claude-models,
  gpt-models, gemini-models, gemma, llama-models, mistral-models, qwen, deepseek-models

**Compare pages (4):** compare/inference-servers.md (engine vs wrapper vs cluster-serving kinds, an engine table, and
"which one for which hardware"), compare/model-gateways.md (gateways table + cloud model platforms table),
compare/model-formats.md (GGUF/safetensors/ONNX + quantisation schemes), compare/open-weight-model-families.md.

No products were dropped and no new slugs were added. No (opt) pages were written.

## Main findings and confusions resolved
- **TGI is archived, not just in maintenance mode.** The README says maintenance mode, and the GitHub API reports
  `archived: true` (last push 2026-03-21). I set maturity to deprecated and the compare page says to avoid it for
  new work.
- **Vertex AI was renamed twice:** Vertex AI -> Gemini Enterprise Agent Platform -> "Gemini platform" (Google
  name-changes page). The `vertex-ai` slug is kept and the rename is explained on the page.
- **Azure AI Foundry is now Microsoft Foundry.** Azure OpenAI is now "Azure OpenAI in Microsoft Foundry models".
  The slug is kept.
- **Triton Inference Server** is branded "Dynamo-Triton" on NVIDIA pages (SECONDARY). The repo still uses the old
  name. Dynamo is a separate cluster layer that orchestrates vLLM, SGLang and TRT-LLM.
- **TensorRT-LLM v1.3.0 removed the TensorRT-engine backend.** PyTorch is now its only backend.
- **NIM 2.x** wraps vLLM or SGLang, one engine per container.
- **Ollama** is split by layer: the local server is L8, the ollama.com registry is L9 distribution and Ollama
  Cloud is L7. It is built on the llama.cpp/ggml backends plus an MLX runtime. The scope of its own "new engine" is
  UNVERIFIED.
- **HF Inference Providers:** its docs say routing "is powered by OpenRouter". This is cross-linked on both pages.
- **Meta:** Llama 4 (Apr 2025) is the latest Llama-branded model. Meta's site now leads with "Muse"; Muse Spark
  Open is open-weight. I found no explicit statement of Meta's 2026 open-weight policy.
- **Gemma 4** is under Apache-2.0. Earlier Gemma generations use the Gemma Terms of Use.
- **Licences checked by me** through GitHub licence metadata or LICENSE files: vLLM, TGI, KServe and Ray are
  Apache-2.0. TensorRT-LLM is Apache-2.0, but some prebuilt kernel directories are under the NVIDIA Software License
  Agreement. LiteLLM is MIT except its `enterprise/` directory.
- **Review fixes:**
  - "Runs on" lines pointed to same-layer engines on NIM, Dynamo, KServe, Ray Serve, LocalAI, OpenRouter and HF
    Inference Providers. I relabelled them "Wraps / Orchestrates / Routes to".
  - Family pages said they "run on" L8 servers. I relabelled these "Loaded by (L8)".
  - OpenRouter linked "OpenAI-compatible API" to the L4 layer page instead of the product slug. Fixed.
  - DeepSeek pointed to the Mistral *models* page instead of the Mistral API. Fixed.
  - I removed unsourced "Bedrock" entries for Llama and gpt-oss from the L9 tables.

## Weak pages (most UNVERIFIED cells)
- sglang: its OpenAI API, weight formats and quantisation are not confirmed (the docs site was not read).
- vertex-ai and azure-ai-foundry-models: API shapes and caching are unknown.
- nvidia-nim: the licence and free developer tier are UNVERIFIED.
- portkey and litellm: the docs sites were rate-limited during research.
- gpt-models: exact API model ids and context windows are unknown.
- deepseek-models: parameter counts are unknown.
- Model names from 2026 vendor pages (GPT-6.x, Gemini 4 Carbon, Claude 5.x, Qwen4, GLM-5.x, Kimi K3) were each read
  from a single vendor source and not cross-checked.

## URL check (reports/area-models-serving-urls.md)
185 unique URLs, 13 non-200:
- 11 are API base URLs quoted as endpoints (404 or 401 on a bare GET; not dead), 1 is a localhost example and 1
  is a code-formatted template.
- The one real dead link was the Ray Serve LLM docs page. I replaced it with https://docs.ray.io/en/latest/serve/llm/index.html
  and upgraded two Ray claims to VERIFIED.
- The compare pages did not exist yet when the checker ran. They cite only product pages, no external URLs.

## Link check
My pages are clean except for links to `openai-compatible-api` and `otel-genai`. These are CORE L4 slugs of
area-protocols-tools, still missing because that area has not finished; I left them in. The other missing targets
the check printed belong to other areas: escaped-pipe links in L3 pages, and compare pages not written yet.

## Follow-ups
- Possible new pages: deepseek-api (L7), qwencloud (L7), meta-model-api (L7), muse (L9 family), workers-ai (L7),
  ollama-cloud (if it should be split out). Opt slugs worth writing: vercel-ai-gateway, replicate, baseten,
  tabbyapi, exo.
- Read the SGLang docs (OpenAI endpoint, quantisation), the NIM EULA and support matrix, the Vertex/Foundry
  API-shape and caching pages, and the LiteLLM proxy docs.
- Read the Gemma 4 and Muse licence texts and the Claude and OpenAI deprecation pages.
- Pin down Ollama's own engine versus llama.cpp from its source (`model/`, `runner/`).
- Re-run the URL checker over compare/ once the other areas link into it.
