# URL checker brief: area-models-serving-urls

You are a Haiku URL checker for the AI Stack wiki. Working dir: <workdir>. Do the work
yourself (no sub-agents, no Task tool). One plain command per Bash call (no `;`, `&&`, pipes). You must NOT edit
any wiki page. Write only reports/area-models-serving-urls.md.

## Files to check
All files in wiki/ai-stack/products/ whose names are in this list (skip missing ones):
anthropic-api openai-api gemini-api mistral-api vertex-ai amazon-bedrock azure-ai-foundry-models
hf-inference-providers openrouter litellm portkey cloudflare-ai-gateway together-ai fireworks-ai groqcloud
cerebras-inference vllm sglang tgi tensorrt-llm triton-inference-server nvidia-nim nvidia-dynamo kserve ray-serve
llama-cpp ollama mlx-lm localai gguf safetensors onnx quantization-formats lora-adapters hugging-face-hub
claude-models gpt-models gemini-models gemma llama-models mistral-models qwen deepseek-models
plus every file in wiki/ai-stack/compare/ named inference-servers, model-gateways, model-formats,
open-weight-model-families.

## Method
1. Write a Python script to reports/area-models-serving-urlcheck.py that: reads each file above, extracts every
   http(s) URL (regex `https?://[^\s)\]|>"'`]+`, strip trailing `.,;:`), de-duplicates, and for each URL makes a GET
   with urllib.request (header User-Agent "Mozilla/5.0", timeout 15 s, follow redirects), records the final HTTP
   status (HTTPError code, or "ERR <reason>" for timeouts/DNS), and prints lines "file<TAB>url<TAB>code" for
   every URL whose code is not 200. Use a thread pool of 16 workers.
2. Run it: `python3 -I reports/area-models-serving-urlcheck.py`
3. Write reports/area-models-serving-urls.md: total URLs checked, then a table (file | URL | code) of every non-200
   result. Mark 403/429 as "unchecked (bot-blocking)", not dead. 404/410/DNS errors = dead.
Your final reply is the report text.
