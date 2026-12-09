# Area-lead brief: area-models-serving (L7 Model API / gateway, L8 Inference server, L9 Model artifact)

You are an Opus AREA LEAD named `area-models-serving`. You MAY spawn agents (via spawn.sh only): exactly 5
Sonnet researchers (cap 3.5 each) and 1 Haiku URL checker (cap 0.8). FIRST read briefs/area-common.md: it is the
rest of this brief (workflow, spawn/wait usage, researcher template, slug registry, link check).

## Your pages
- Layer pages (you write them): layers/l7-model-api-gateway.md, layers/l8-inference-server.md,
  layers/l9-model-artifact.md.
  - L7 = tokens in/out over the network; somebody else chose and runs the server. Sub-kinds: first-party model
    APIs (Anthropic, OpenAI, Gemini, Mistral), cloud model platforms (Bedrock, Vertex AI, Azure AI Foundry
    Models), open-model inference providers (Together, Fireworks, Groq, Cerebras, HF Inference Providers),
    routers/gateways (OpenRouter hosted; LiteLLM, Portkey self-hostable; Cloudflare AI Gateway). Table columns:
    product, vendor, sub-kind, operated_by, API shapes offered (own / OpenAI-compatible / Anthropic-compatible),
    whose models, hosted tools?, batch/caching?, license (for gateways), maturity.
  - L8 = the process that loads weights and runs the forward pass. Sub-kinds: datacenter GPU servers (vLLM,
    SGLang, TGI, TensorRT-LLM, Triton Inference Server, NIM, Dynamo), local/desktop engines (llama.cpp, Ollama,
    MLX-LM, LocalAI), orchestration/serving layers on Kubernetes (KServe, Ray Serve). Table columns: product,
    vendor, license, weight formats loaded (L9), backends (CUDA / ROCm / Metal / Vulkan / CPU), API exposed
    (OpenAI-compatible?), batching/scheduling (continuous batching, prefix cache), multi-GPU / multi-node,
    quantisation support, latest version + date.
  - L9 = formats, adapters, quantised artifacts, model families, the hub. Two tables: formats (format, what it
    stores, who reads it, quantisation, safety [pickle vs not]) and model families (family, vendor, open-weight or
    API-only, license, current generation as of Dec 2026 with source, where it is served).
- Product pages: the area-models-serving lists in the registry (CORE 43; aim 43-47 pages. This is the largest
  area: keep pages near the lower word bound and give each researcher 8-9 items).
- Compare pages (you write them): compare/inference-servers.md (the L8 table in depth, incl. "which one for
  which hardware"), compare/model-gateways.md (OpenRouter, LiteLLM, Portkey, Cloudflare AI Gateway, + cloud model
  platforms as a second table), compare/model-formats.md (GGUF vs safetensors vs ONNX; AWQ/GPTQ/EXL2/bnb),
  compare/open-weight-model-families.md (Llama, Gemma, Mistral, Qwen, DeepSeek) if budget allows.

## Suggested slices (5 researchers)
1. First-party and cloud model APIs: anthropic-api, openai-api, gemini-api, mistral-api, vertex-ai,
   amazon-bedrock, azure-ai-foundry-models, hf-inference-providers
2. Gateways and open-model providers: openrouter, litellm, portkey, cloudflare-ai-gateway, together-ai,
   fireworks-ai, groqcloud, cerebras-inference
3. Datacenter inference servers: vllm, sglang, tgi, tensorrt-llm, triton-inference-server, nvidia-nim,
   nvidia-dynamo, kserve, ray-serve
4. Local engines and formats: llama-cpp, ollama, mlx-lm, localai, gguf, safetensors, onnx,
   quantization-formats, lora-adapters
5. Hub and model families: hugging-face-hub, claude-models, gpt-models, gemini-models, gemma, llama-models,
   mistral-models, qwen, deepseek-models

## Things to pin down (typical confusions in this area)
- Model (L9) vs API that serves it (L7) vs server process (L8): Claude models / Anthropic API; Gemini models /
  Gemini API / Vertex AI; open weights served by vLLM behind Together.
- Model-family pages: one page per family, the CURRENT generation and model ids as of December 2026 from the
  vendor's models page (cite it; do not rely on memory; versions moved a lot in 2026), licence (open-weight vs
  API-only), where available. No benchmark claims without the vendor's own source, marked MARKETING.
- Ollama: an L8 server built on llama.cpp (and its own engine) with a model registry and, now, a cloud offering;
  say which part is which. LM Studio is owned by area-surface (slug lm-studio).
- TGI status (maintenance mode?) with source. Triton Inference Server's current name (Dynamo-Triton?) with
  source. NIM = packaged containers around several engines; Dynamo = distributed serving framework.
- Gateways: LiteLLM (open-source proxy + SDK) vs OpenRouter (hosted marketplace); which are self-hostable.
- Cloud platforms: Bedrock (L7) vs Bedrock AgentCore (L6, other area); Vertex AI vs Gemini Enterprise Agent
  Platform naming; Azure OpenAI vs Foundry Models naming: verify current names.
- Formats: GGUF belongs to the ggml/llama.cpp project (ggml is L11, slug ggml, area-compute); safetensors vs
  pickle safety; ONNX the format (L9, slug onnx) vs ONNX Runtime (L10, slug onnx-runtime, area-compute).
- L8 "Runs on" links go down to area-compute slugs: cuda, rocm, metal, vulkan, pytorch, mlx, tensorrt, ggml.

## Acceptance
3 layer pages, >=43 product pages with full frontmatter, >=3 compare pages, link check clean for your pages,
reports/area-models-serving.md written (and reports/area-models-serving-urls.md by the Haiku agent).
