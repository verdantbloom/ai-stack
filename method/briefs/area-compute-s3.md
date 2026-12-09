# Researcher brief: area-compute-s3 (L12 open GPU APIs + L15 ISAs / code levels)

You are researcher area-compute-s3 for the AI Stack wiki, area area-compute. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (never start agents, never use the Task tool). One plain command per Bash call (no `;`,
`&&`, pipes). Write only inside wiki/ai-stack/products/ and reports/. Primary sources first (specs, Khronos/W3C,
vendor ISA manuals, GitHub). Every claim gets a source URL + access date 2026-12-08 and an evidence level: VERIFIED
(read in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED
(source failed/404 - never write "not supported" because a page failed). Never invent a product, feature, version or
date; write "unknown". Public information only. No marketing adjectives.

Per page: 350-700 words (L15 pages may be 250-450); frontmatter with all 8 keys (title, layer, also_layers, role,
operated_by, license, maturity, vendor); first paragraph = what it is, who governs it, what it is NOT; a "Where it
sits" block; a Capabilities table of 5-9 rows (capability | detail | evidence | source); "Limits and gotchas";
"Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity carries a date and source (spec version + date).
"Alternatives" lists same-layer products only.

L12 pages: role runtime; operated_by local; licence = the spec's model (e.g. "open standard (Khronos), royalty-free"
- put it in license as e.g. "open standard (Khronos)"); vendor = the standards body. Include: hardware, languages,
compiler + IR (SPIR-V, WGSL...), latest spec version + date, who uses it in AI (with source: e.g. llama.cpp Vulkan
backend, ncnn, ONNX Runtime WebGPU EP, WebLLM, PyTorch XPU).
L15 pages: role compute; operated_by local; name the licensing model in the first paragraph and in license (e.g.
"proprietary ISA (licensed by Arm)", "open standard (RISC-V International)", "proprietary, documented virtual ISA").
Include the AI-relevant extensions (AVX-512, AVX10, AMX; NEON, SVE/SVE2, SME/SME2; RVV 1.0 and matrix extension
status; PTX versions and tensor-core instructions like wgmma/tcgen05). Keep the ISA (L15) apart from chips (L16).
For ptx and sass, explain the lowering: CUDA C++/Triton -> NVVM IR (LLVM) -> PTX (virtual ISA, documented, forward-
compatible via JIT) -> ptxas -> SASS (real machine code, per architecture, only partially documented: the CUDA
Binary Utilities doc lists instructions; no full encoding spec). Say exactly what NVIDIA documents, with sources.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else is plain text:
- layers: l10-ml-framework, l11-kernels-libraries, l12-gpu-runtime-compiler, l13-driver-os-container,
  l15-isa-machine-code, l16-silicon-hardware
- products: vulkan, sycl-oneapi, opencl, webgpu, x86-64, arm64, risc-v, ptx, sass, spir-v (your slice); cuda, rocm,
  metal, triton-lang, ggml, onednn, pytorch, onnx-runtime, openvino, nvidia-h100, nvidia-blackwell, apple-silicon,
  amd-instinct, aws-trainium (neighbours); llama-cpp (L8).

Items (work in this order; slug | product | layer | also_layers | pin down | starting URLs):
1. vulkan | Vulkan (compute) | L12 | [] | Khronos; compute shaders; GLSL/HLSL/Slang -> SPIR-V; cooperative matrix
   extension (VK_KHR_cooperative_matrix) for AI; llama.cpp Vulkan backend; latest 1.4.x | https://www.vulkan.org/ ,
   https://registry.khronos.org/vulkan/
2. sycl-oneapi | SYCL and oneAPI (Intel DPC++) | L12 | [] | SYCL = Khronos spec (2020); oneAPI = spec now under UXL
   Foundation; Intel DPC++ compiler; AdaptiveCpp; PyTorch XPU uses SYCL | https://www.khronos.org/sycl/ ,
   https://uxlfoundation.org/ , https://github.com/intel/llvm
3. opencl | OpenCL | L12 | [] | Khronos; 3.0.x; role in AI today (llama.cpp OpenCL backend for Adreno, mobile) |
   https://www.khronos.org/opencl/
4. webgpu | WebGPU (and WGSL) | L12 | [] | W3C spec status (Candidate Recommendation?), browsers shipping it (Chrome,
   Safari 26, Firefox 141 - verify), WGSL; Dawn/wgpu; AI use: ONNX Runtime Web, Transformers.js, WebLLM |
   https://www.w3.org/TR/webgpu/ , https://gpuweb.github.io/gpuweb/
5. x86-64 | x86-64 (AVX-512, AVX10, AMX) | L15 | [] | Intel + AMD; proprietary ISA (no open licence); AMX tile
   instructions for BF16/INT8 matmul on Xeon; AVX10 | https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html
6. arm64 | Arm AArch64 (NEON, SVE, SME) | L15 | [] | Arm licensing model (architecture licence vs core licence);
   SVE2, SME/SME2; Apple M4 has SME (source) | https://developer.arm.com/Architectures/A-Profile%20Architecture
7. risc-v | RISC-V (RVV) | L15 | [] | RISC-V International open standard; RVV 1.0 ratified date; RVA23 profile;
   matrix extension status (in progress?) | https://riscv.org/ , https://github.com/riscv/riscv-v-spec
8. ptx | NVIDIA PTX (and the NVCC/NVVM path) | L15 | [L12] | virtual ISA; PTX ISA latest version (9.x?) + date;
   JIT; wgmma (Hopper), tcgen05 (Blackwell); NVVM IR spec | https://docs.nvidia.com/cuda/parallel-thread-execution/ ,
   https://docs.nvidia.com/cuda/nvvm-ir-spec/
9. sass | NVIDIA SASS (machine code) | L15 | [] | per-arch (sm_90, sm_100...); cuobjdump/nvdisasm; CUDA Binary
   Utilities instruction set reference; what is not documented; community reverse-engineering (e.g. papers on
   Volta/Turing microbenchmarking, MaxAs/CuAssembler) marked SECONDARY |
   https://docs.nvidia.com/cuda/cuda-binary-utilities/
10. spir-v | SPIR-V | L15 | [L12] | Khronos IR used by Vulkan, OpenCL, SYCL; version 1.6; LLVM SPIR-V backend;
    it is an IR, not a machine ISA - drivers compile it to the GPU's ISA | https://registry.khronos.org/SPIR-V/

Budget is tight (cap $3.5): at most ~5 fetches per product. Write each page as soon as you have enough for it, then
go to the next; do not hold pages back to the end. Finish with reports/area-compute-s3.md (pages written, sources
that failed, gaps). Your final reply: the report text.
