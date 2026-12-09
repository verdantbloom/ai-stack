# Report: area-compute-s2 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
cuda, rocm, metal (L12); cublas, cudnn, flashattention, triton-lang, cutlass, ggml, onednn, nccl (L11). All 11 done.

## Key findings
- CUDA: Toolkit 13.5 Update 1 (archive lists 13.5.1, December 2026); NVCC 13.5.79, cuBLAS 13.11.0.59. A "CUDA TILE-IR AS" component exists, but cuTile and CUDA Python were not documented from a page I read.
- ROCm: docs now show "ROCm Core SDK 10.2.0" (2026-11-18), not 7.x. TheRock has been the build system since 7.14. The GitHub latest-release API still returned rocm-7.14.0 (2026-07-16).
- cuDNN: backend 9.29.0. The frontend is Apache-2.0, not MIT as the brief assumed.
- FlashAttention: FA2 (Ampere/Ada/Hopper, plus a ROCm port), FA3 beta (Hopper only), FA4 in CuTeDSL (Hopper/Blackwell, `pip install flash-attn-4`). BSD-3.
- CUTLASS 4.9.0 (Dec 2026); CuTe DSL was a public beta per the README.
- NCCL 2.32.7 in the release notes; licence mostly Apache-2.
- ggml: MIT; the ggml.ai team joined Hugging Face on 2026-02-20 (SECONDARY sources only).
- oneDNN: Apache-2.0, hosted by UXL Foundation.
- Triton: MIT-style licence; supports NVIDIA CC 8.0+ and AMD ROCm 6.2+.

## Gaps / UNVERIFIED
- Metal: MPS/MPS Graph documentation not read (developer.apple.com documentation is JS-rendered); MSL -> AIR chain and the latest version/date are unverified; the Metal 4 ML details are SECONDARY (search summary).
- CUDA: nvcc -> NVVM -> PTX -> SASS pipeline wording not read from a page; release date of 13.5.0 unknown.
- ROCm: compiler (amdclang / LLVM AMDGPU) and per-component licences not checked.
- ggml: named GPU backends (CUDA/Metal/Vulkan/HIP/SYCL) not found in the README text I read; the README only says "CPU, GPU, NPU, and browser". The primary Hugging Face announcement was not fetched.
- GitHub API was rate limited, so version numbers and dates for FlashAttention, cuDNN frontend, oneDNN, ggml and Triton are unknown.
- "Called by" lists are partly general knowledge and are marked SECONDARY in the pages.

## Follow-ups
- Read the Metal Shading Language spec and the MPS Graph docs.
- Check the CUDA Programming Guide for cuTile and CUDA Python.
- Add an RCCL page (AMD counterpart of NCCL).
- Fetch the Hugging Face ggml announcement blog for a primary source.
- Delete the leftover scratch files `reports/_tmp_*` (the shell refused the rm without approval).
