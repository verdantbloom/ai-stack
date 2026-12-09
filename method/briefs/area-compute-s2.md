# Researcher brief: area-compute-s2 (L11 kernel libraries + CUDA/ROCm/Metal at L12)

You are researcher area-compute-s2 for the AI Stack wiki, area area-compute. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (never start agents, never use the Task tool). One plain command per Bash call (no `;`,
`&&`, pipes). Write only inside wiki/ai-stack/products/ and reports/. Primary sources first (vendor docs, GitHub
repos/READMEs, release pages, specs, papers). Every claim gets a source URL + access date 2026-12-08 and an evidence
level: VERIFIED (read in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc),
UNVERIFIED (source failed/404 - never write "not supported" because a page failed). Never invent a product,
feature, version or date; write "unknown". Public information only. No marketing adjectives.

Per page: 350-700 words (L11 pages may be 250-450); frontmatter with all 8 keys (title, layer, also_layers, role,
operated_by, license, maturity, vendor); first paragraph = what it is, who runs it (operated_by), what it is NOT; a
"Where it sits" block; a Capabilities table of 5-9 rows (capability | detail | evidence | source); "Limits and
gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity carries a date and source. Check the
product's CURRENT name, owner and status as of December 2026. If a product cannot be confirmed from a primary
source, write a short stub that says so. "Alternatives" lists same-layer products only.

L11 pages (role library): include what it implements, target hardware, license, latest version + date, and
"called by" (which L10 frameworks / L8 servers use it, with source). L12 pages (role runtime): include hardware,
languages, compiler + IR (e.g. nvcc -> NVVM IR -> PTX -> SASS; HIP -> LLVM AMDGPU; MSL -> AIR), open vs proprietary
(per component), latest version + date, who uses it in AI. operated_by: local (installed on your machine).

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else is plain text:
- layers: l8-inference-server, l10-ml-framework, l11-kernels-libraries, l12-gpu-runtime-compiler,
  l13-driver-os-container, l15-isa-machine-code, l16-silicon-hardware
- products: cublas, cudnn, flashattention, triton-lang, cutlass, ggml, onednn, nccl, cuda, rocm, metal (your slice);
  pytorch, jax, tensorflow, onnx-runtime, mlx, tensorrt, xla, openvino, vulkan, sycl-oneapi, opencl, webgpu, ptx,
  sass, spir-v, x86-64, arm64, nvidia-gpu-driver, nvidia-h100, nvidia-blackwell, amd-instinct, apple-silicon
  (neighbours); vllm, sglang, llama-cpp, tensorrt-llm, ollama, triton-inference-server, gguf (L8/L9).

Items (work in this order; slug | product | layer | also_layers | pin down | starting URLs):
1. cuda | CUDA (toolkit, language, runtime) | L12 | [L11] | CUDA is several things: C++ language extension +
   nvcc/NVVM compiler (L12), runtime/driver API (L12), library family cuBLAS/cuDNN (L11, own pages), kernel driver
   (L13, nvidia-gpu-driver). Latest CUDA 13.x version+date; CUDA Python / CUDA Tile (cuTile) if documented; license
   (proprietary EULA) | https://docs.nvidia.com/cuda/ , https://developer.nvidia.com/cuda-toolkit-archive
2. rocm | AMD ROCm (incl. HIP) | L12 | [L11] | ROCm = platform; HIP = CUDA-like language/runtime; compiler
   (amdclang/LLVM AMDGPU backend); hipify; supported GPUs (Instinct + some Radeon); latest 7.x version+date; licence
   (mostly MIT/open) | https://rocm.docs.amd.com/ , https://github.com/ROCm/ROCm/releases
3. metal | Apple Metal (incl. Metal Performance Shaders / MPS Graph) | L12 | [L11] | Metal Shading Language ->
   AIR; MPS/MPSGraph as library; PyTorch "mps" backend, MLX and llama.cpp use Metal; Metal 4 if documented |
   https://developer.apple.com/metal/ , https://developer.apple.com/documentation/metalperformanceshaders
4. cublas | cuBLAS | L11 | [] | BLAS/GEMM on NVIDIA GPUs; cuBLASLt | https://docs.nvidia.com/cuda/cublas/
5. cudnn | cuDNN | L11 | [] | DNN primitives, graph API, fused attention (SDPA); frontend open-source (MIT) vs backend
   proprietary; latest 9.x | https://docs.nvidia.com/deeplearning/cudnn/ , https://github.com/NVIDIA/cudnn-frontend
6. flashattention | FlashAttention | L11 | [] | Dao-AILab; versions FA2/FA3/FA4 (verify what exists and for which
   GPUs); papers; licence BSD-3; ROCm port | https://github.com/Dao-AILab/flash-attention , arxiv papers
7. triton-lang | Triton (language and compiler, OpenAI) | L11 | [L12] | Python DSL for GPU kernels; compiles via MLIR
   -> LLVM -> PTX/AMDGCN; used by TorchInductor; NOT Triton Inference Server (L8, slug triton-inference-server) |
   https://github.com/triton-lang/triton , https://triton-lang.org/
8. cutlass | CUTLASS (incl. CuTe, CuTe DSL) | L11 | [] | NVIDIA C++ templates for GEMM; CuTe; Python CuTe DSL;
   BSD-3 | https://github.com/NVIDIA/cutlass
9. ggml | ggml | L11 | [] | tensor library under llama.cpp (L8) and whisper.cpp; backends CPU/CUDA/Metal/Vulkan/
   SYCL/HIP; ggml.ai; Hugging Face acquisition/joining (verify, 2026?); NOT GGUF (L9) or llama.cpp (L8) |
   https://github.com/ggml-org/ggml , https://github.com/ggml-org/llama.cpp
10. onednn | oneDNN | L11 | [] | Intel (UXL Foundation?) CPU/GPU DNN primitives; used by PyTorch/TF/OpenVINO; Apache-2.0
    | https://github.com/uxlfoundation/oneDNN
11. nccl | NCCL | L11 | [] | collective comms (all-reduce etc.) multi-GPU/multi-node; NVLink/InfiniBand; RCCL is the
    AMD counterpart (plain text) | https://github.com/NVIDIA/nccl , https://docs.nvidia.com/deeplearning/nccl/

Budget is tight (cap $3.5): at most ~5 fetches per product. Write each page as soon as you have enough for it, then
go to the next; do not hold pages back to the end. Finish with reports/area-compute-s2.md (pages written, sources
that failed, gaps). Your final reply: the report text.
