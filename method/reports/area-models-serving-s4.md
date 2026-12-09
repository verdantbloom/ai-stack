# Report: area-models-serving-s4

## Pages written (wiki/ai-stack/products/)
llama-cpp, ollama, mlx-lm, localai, gguf, safetensors, onnx, quantization-formats, lora-adapters (9 of 9).

## Sources checked (all accessed 2026-12-08)
GitHub READMEs/docs: ggml-org/llama.cpp (README, build.md, tools/server/README.md), ollama/ollama (README, docs/development.md, cloud.mdx, anthropic-compatibility.mdx, LICENSE), ml-explore/mlx-lm (README, SERVER.md, LICENSE), mudler/LocalAI README, ggml gguf.md, huggingface/safetensors README, onnx/onnx (README, Versioning.md, Operators.md), vllm-project/llm-compressor, AutoAWQ, ExLlamaV3, GPTQModel, huggingface/peft, HF transformers quantization overview, HF blog on the safetensors audit, arXiv abs pages (2306.00978, 2210.17323, 2106.09685, 2305.14314), PyPI JSON for onnx.

## Key findings
- llama.cpp now has two tag schemes: stable v1.x (v1.1.1, 2026-12-04) and nightly bNNNN (b13083, 2026-12-08); CLI is `llama cli` / `llama serve`; server also lists an Anthropic Messages-compatible route.
- Ollama: README lists llama.cpp as "Supported backends"; dev docs show GGML backends and an MLX Metal build; cloud (ollama.com) is a separate hosted service. Latest v0.40.21 (2026-12-04).
- AutoAWQ is officially deprecated, adopted by vLLM's llm-compressor.

## Gaps / unverified
- Ollama: scope of the "own newer engine" vs llama.cpp not found in the sources read; OpenAI-compat endpoint list not read (docs page exists; the raw docs/openai.mdx path 404ed); batching and quant formats unknown.
- safetensors latest release unknown (GitHub API rate-limited; HF org path returned nothing). Trail of Bits PDF not read (blog only). Repo may be moving to a safetensors org.
- ONNX: exact highest opset not extracted (docs show operators at opset 27+); LF AI & Data hosting not confirmed; onnx.ai not fetched.
- EXL2 (ExLlamaV2), bitsandbytes detail, SGLang multi-LoRA, vLLM multi-LoRA details: UNVERIFIED/partial.
- LocalAI compatibility-table page not fetched. GGUF page's licence line says MIT based on the ggml LICENSE file first line.
- Link targets to other pages (ggml, mlx, metal, etc.) assumed to exist per the brief.

## Follow-ups
- Read Ollama's engine docs (ollama/ollama `model/`, `runner/`) to pin the llama.cpp vs own-engine split.
- Fetch the vLLM and SGLang LoRA docs for a proper multi-LoRA comparison.
- Retry GitHub API for safetensors and llama.cpp release dates once the rate limit clears.
