# Researcher brief: area-models-serving-s4 (local engines L8 and artifact formats L9)

You are researcher area-models-serving-s4 for the AI Stack wiki, area area-models-serving. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (no sub-agents, no Task tool). One plain command per Bash call (no `;`, `&&`, pipes).
Write only inside wiki/ai-stack/ and reports/. Primary sources first (GitHub READMEs, specs, docs). Every claim gets
a source URL and access date 2026-12-08, marked VERIFIED, SECONDARY or MARKETING. A failed/404 source = UNVERIFIED,
never "not supported". Never invent a product, feature, version or date; write "unknown". No secrets.

## Items (slug | product | layer | also_layers | pin down | start URLs)
1. llama-cpp | llama.cpp | L8 | [] | built on ggml (L11, slug ggml); llama-server OpenAI-compatible; backends
   (CPU, CUDA, Metal, Vulkan, HIP, SYCL...); GGUF only; release cadence (build numbers bNNNN) + latest; repo moved
   to ggml-org | https://github.com/ggml-org/llama.cpp
2. ollama | Ollama | L8 | [L7 for Ollama Cloud, if verified] | WHICH PART IS WHICH: local server (built on
   llama.cpp/ggml and its own newer engine: cite), model registry ollama.com (L9 distribution), Ollama Cloud / cloud
   models (L7, verify); OpenAI- and Anthropic-compatible API?; licence MIT; latest release | https://github.com/ollama/ollama , https://docs.ollama.com/
3. mlx-lm | MLX-LM | L8 | [] | Apple Silicon only; built on MLX (L10, slug mlx); mlx_lm.server OpenAI-like;
   quantisation; LoRA fine-tuning; repo location (ml-explore/mlx-lm) | https://github.com/ml-explore/mlx-lm
4. localai | LocalAI | L8 | [] | OpenAI-compatible drop-in that wraps several backends (llama.cpp, vLLM, etc.);
   licence; latest release | https://github.com/mudler/LocalAI
5. gguf | GGUF (format) | L9 | [] | owned by ggml project; what it stores (tensors + metadata + tokenizer);
   quant types (Q4_K_M, IQ...); who reads it (llama.cpp, Ollama, LM Studio...) | https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
6. safetensors | safetensors | L9 | [] | Hugging Face format; no code execution vs pickle; header layout; security
   audit (Trail of Bits 2023) | https://github.com/huggingface/safetensors , https://huggingface.co/docs/safetensors
7. onnx | ONNX (the format) | L9 | [] | open graph format (LF AI & Data); opset versions, latest ONNX release; NOT
   ONNX Runtime (L10, slug onnx-runtime) | https://github.com/onnx/onnx , https://onnx.ai/
8. quantization-formats | Quantisation formats (AWQ, GPTQ, EXL2/EXL3, bitsandbytes, FP8/NVFP4, MXFP4) | L9 | [] |
   one page, one row per scheme: who produces it (AutoAWQ deprecated? llm-compressor, GPTQModel), who loads it (vLLM,
   TGI, ExLlamaV2/V3, transformers); papers | https://github.com/vllm-project/llm-compressor , https://huggingface.co/docs/transformers/main/en/quantization/overview
9. lora-adapters | LoRA adapters (LoRA / PEFT) | L9 | [] | paper (Hu et al. 2021), QLoRA; PEFT library;
   multi-LoRA serving in vLLM/SGLang; GGUF LoRA in llama.cpp | https://github.com/huggingface/peft , https://arxiv.org/abs/2106.09685

## Per page
350-500 words (keep near the lower bound); frontmatter with all 8 keys (title, layer, also_layers, role,
operated_by, license, maturity, vendor). L8: role inference-server, operated_by local or self-hosted. L9 formats:
role model, operated_by local (or self-hosted), license = the spec/library licence. First paragraph: what it is,
who runs it, what it is NOT. "Where it sits" with Runs on links DOWN to: ggml, mlx, metal, cuda, rocm, vulkan,
sycl-oneapi, pytorch, apple-silicon, onnx-runtime. Capabilities table 5-9 rows (capability | detail | evidence |
source URL + 2026-12-08); for L8: formats loaded, backends, OpenAI-compatible API, batching, quantisation, latest
version + date; for L9: what it stores, quantisation, who reads/writes it, safety (pickle or not). "Limits and
gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity with date + source.

## Links
Wikilinks only like [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l1-application, l7-model-api-gateway, l8-inference-server, l9-model-artifact, l10-ml-framework,
l11-kernels-libraries, l12-gpu-runtime-compiler, l16-silicon-hardware.
Slugs you may link: your 9 slugs; L8 peers: vllm, sglang, tgi, tensorrt-llm, triton-inference-server; L1:
lm-studio, open-webui, jan; L9: hugging-face-hub, llama-models, qwen, gemma; L4: openai-compatible-api; lower
layers: the list above. Anything else = plain text.

Budget is tight (cap $3.5): at most ~5 fetches per product. Write each page as soon as you have enough, in list
order. Finish with reports/area-models-serving-s4.md (pages written, sources that failed, gaps). Your final reply
is the report text.
