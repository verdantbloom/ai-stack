# Researcher brief: area-models-serving-s3 (datacenter inference servers, L8)

You are researcher area-models-serving-s3 for the AI Stack wiki, area area-models-serving. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (no sub-agents, no Task tool). One plain command per Bash call (no `;`, `&&`, pipes).
Write only inside wiki/ai-stack/ and reports/. Primary sources first (GitHub READMEs, release pages, docs). Every
claim gets a source URL and access date 2026-12-08, marked VERIFIED, SECONDARY or MARKETING. A failed/404 source =
UNVERIFIED, never "not supported". Never invent a product, feature, version or date; write "unknown". Version
numbers: take the latest release + date from the GitHub releases page (or `gh release list -R owner/repo -L 3` if gh
works). No secrets.

## Items (slug | product | layer | also_layers | pin down | start URLs)
1. vllm | vLLM | L8 | [] | licence, backends (CUDA, ROCm, TPU, CPU, others), PagedAttention, continuous batching,
   prefix caching, OpenAI-compatible server, TP/PP/multi-node, quantisation formats, latest release |
   https://github.com/vllm-project/vllm , https://docs.vllm.ai/
2. sglang | SGLang | L8 | [] | RadixAttention, OpenAI-compatible, backends, multi-node, latest release |
   https://github.com/sgl-project/sglang
3. tgi | Text Generation Inference (Hugging Face) | L8 | [] | STATUS: maintenance mode? (README notice; cite);
   licence history (HFOIL -> Apache-2.0); backends | https://github.com/huggingface/text-generation-inference
4. tensorrt-llm | TensorRT-LLM | L8 | [L10? no: []] | NVIDIA-only; PyTorch-based backend vs TensorRT engines;
   trtllm-serve OpenAI-compatible; licence | https://github.com/NVIDIA/TensorRT-LLM
5. triton-inference-server | Triton Inference Server (NVIDIA) | L8 | [] | CURRENT name (renamed "Dynamo-Triton"
   or folded into NVIDIA Dynamo? verify with source); multi-framework backends (TensorRT-LLM, vLLM, Python, ONNX
   Runtime, PyTorch); NOT the Triton language (slug triton-lang, L11) | https://github.com/triton-inference-server/server
6. nvidia-nim | NVIDIA NIM | L8 | [L7: the hosted API catalog build.nvidia.com is L7-ish; say so] | packaged
   containers wrapping engines (TensorRT-LLM, vLLM, SGLang); licence (NVIDIA AI Enterprise; free dev tier?);
   OpenAI-compatible | https://docs.nvidia.com/nim/
7. nvidia-dynamo | NVIDIA Dynamo | L8 | [] | distributed serving framework: disaggregated prefill/decode, KV-aware
   routing, sits above vLLM/SGLang/TRT-LLM engines; licence; latest release | https://github.com/ai-dynamo/dynamo
8. kserve | KServe | L8 | [L13? no: []] | Kubernetes model-serving layer (InferenceService CRD); LLM runtime uses
   vLLM / Hugging Face runtime; CNCF status; latest release | https://github.com/kserve/kserve , https://kserve.github.io/website/
9. ray-serve | Ray Serve (incl. Ray Serve LLM) | L8 | [] | Anyscale/Ray project; serving library on Ray; LLM APIs
   wrap vLLM; Ray joined PyTorch Foundation (verify) | https://docs.ray.io/en/latest/serve/index.html

## Per page
350-500 words (keep near the lower bound); frontmatter with all 8 keys (title, layer, also_layers, role,
operated_by, license, maturity, vendor). role: inference-server; operated_by: self-hosted. First paragraph: what
it is, who runs it, what it is NOT. "Where it sits" block with Runs on links DOWN to these slugs where true: cuda,
rocm, pytorch, tensorrt, xla, google-tpu, kubernetes, docker, nvidia-h100, nvidia-blackwell, amd-instinct,
flashattention, nccl, triton-lang. Capabilities table 5-9 rows (capability | detail | evidence | source URL +
2026-12-08) covering: weight formats loaded (safetensors, GGUF, AWQ/GPTQ/FP8...), backends, OpenAI-compatible API,
batching/scheduling (continuous batching, prefix cache), multi-GPU/multi-node, quantisation, latest version + date.
"Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity with date + source.

## Links
Wikilinks only like [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l7-model-api-gateway, l8-inference-server, l9-model-artifact, l10-ml-framework, l11-kernels-libraries,
l12-gpu-runtime-compiler, l13-driver-os-container, l16-silicon-hardware.
Slugs you may link: your 9 slugs; L8 peers: llama-cpp, ollama, mlx-lm, localai; L9: safetensors, gguf, onnx,
quantization-formats, lora-adapters, hugging-face-hub; L4: openai-compatible-api; lower layers: the list above plus
onnx-runtime. Anything else = plain text.

Budget is tight (cap $3.5): at most ~5 fetches per product. Write each page as soon as you have enough, in list
order. Finish with reports/area-models-serving-s3.md (pages written, sources that failed, gaps). Your final reply
is the report text.
