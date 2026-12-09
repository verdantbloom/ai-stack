# Report: area-compute (L10-L16), 2026-12-08

## Acceptance
| criterion | status |
|---|---|
| 7 layer pages | done: l10-ml-framework, l11-kernels-libraries, l12-gpu-runtime-compiler, l13-driver-os-container, l14-compute-infrastructure, l15-isa-machine-code, l16-silicon-hardware. Comparison tables filled, one linked row per product |
| >=53 product pages, full frontmatter | 55 pages (53 CORE + optional nvidia-rubin, dgx-spark); all 8 frontmatter keys present on all 55 (checked by script) |
| >=3 compare pages | 5: gpu-runtimes, ai-accelerators, gpu-clouds, ml-frameworks, sandbox-isolation (each same-layer only) |
| link check clean for my pages | 0 broken wikilinks across my 67 files (55 product + 7 layer + 5 compare) |
| URL report | reports/area-compute-urls.md (Haiku): 265 unique URLs, 31 non-200 (5 dead, 20 bot-blocked, 6 errors/timeouts) |

## Pages written, by layer
- L10 (s1): pytorch, jax, tensorflow, onnx-runtime, mlx, tensorrt, xla, openvino, executorch, core-ml
- L11 (s2): cublas, cudnn, flashattention, triton-lang (also L12), cutlass, ggml, onednn, nccl
- L12 (s2/s3): cuda (also L11), rocm (also L11), metal (also L11), vulkan, sycl-oneapi, opencl, webgpu
- L13 (s4): nvidia-gpu-driver, nvidia-container-toolkit, linux-kernel, docker, kubernetes, firecracker, gvisor
- L14 (s4/s5): aws-ec2, google-compute-engine, azure-vms, coreweave, lambda-cloud, runpod, modal (also L5)
- L15 (s3): x86-64, arm64, risc-v, ptx (also L12), sass, spir-v
- L16 (s5): nvidia-h100, nvidia-blackwell, amd-instinct, google-tpu, aws-trainium, apple-silicon, hbm, intel-gaudi,
  nvidia-rubin (opt), dgx-spark (opt)
- Compare (lead): gpu-runtimes, ai-accelerators, gpu-clouds, ml-frameworks, sandbox-isolation
- No products dropped. Added only the two registry optionals. No new slugs.

## Review work by the lead (what changed after the researchers)
1. **Out-of-date L10 versions.** s1 and s3 had no page-fetch tool and worked from search snippets. Their versions
   were often stale. I read every repo's latest release via the GitHub API (`gh api`) and corrected these:
   TensorRT 10.16.1 -> **11.5** (2026-11-18); ONNX Runtime 1.26.0 -> **1.32.0** (2026-11-13); TensorFlow 2.21 ->
   **2.22.0** (2026-11-30); JAX 0.11.0 -> **0.12.1** (2026-11-18); OpenVINO 2026.4 -> **2026.5.0** (2026-11-30); MLX 0.32.4 ->
   **0.32.5** (2026-11-25); ExecuTorch "unknown" -> **1.6.0** (2026-11-12). PyTorch 2.15.0 (2026-10-28) was confirmed.
   I also added missing release versions for ggml v1.2.0, oneDNN v3.14.2, Triton v3.9.0, NCCL 2.32.7-1 and
   FlashAttention v2.8.3.post2.
2. **Licences verified.** I checked GitHub licence metadata and LICENSE files. PyTorch and ExecuTorch are
   BSD-3-style. The open-source parts of TensorRT are Apache-2.0. The cuDNN frontend is Apache-2.0, not MIT as my
   brief guessed; s2 caught this. The open GPU kernel modules are MIT/GPL dual. Also checked: Triton MIT; NCCL
   Apache-2.0 with BSD parts; CUTLASS BSD-3. About 15 UNVERIFIED licence rows became VERIFIED.
3. **UNVERIFIED rows upgraded from READMEs and docs.** Roughly 30 rows on the L10/L12/L15 pages: PyTorch role and
   backends; JAX/XLA; MLX lazy evaluation, unified memory and the `mlx[cuda]` Linux backend; the ONNX Runtime EP
   list; the ExecuTorch .pte format and delegates; OpenVINO input formats; the ONNX parser in TensorRT; WebGPU W3C
   CRD of 2026-11-16; SPIR-V 1.6 rev 7 (2026-03-12) with full revision dates; SYCL 2020 rev 11; llama.cpp OpenCL
   Adreno backend; AVX-512 on AMD Zen 4; Metal MPS/MPSGraph.
4. **PTX/SASS (the brief's "what is documented" question).** Confirmed from NVIDIA pages: the current doc is PTX ISA
   9.5. NVVM IR is "based on the LLVM IR" and has two dialects, LLVM 7.0.1 and a modern LLVM 22.1.0 dialect that
   supports Blackwell and later only. The SASS "Instruction Set Reference" in CUDA Binary Utilities has per-family
   opcode lists (Turing, Ampere/Ada, Hopper, "Blackwell and Rubin") and no encoding spec. Community reverse
   engineering is cited as SECONDARY: CuAssembler, MaxAs, and Jia et al. arXiv 1804.06826.
5. **ROCm version confusion resolved.** The docs show "ROCm Core SDK 10.2.0" (2026-11-18), while GitHub's latest
   ROCm/ROCm release is rocm-7.14.0. I verified the docs. AMD moved releases to TheRock after 7.14, so the GitHub
   page lags. s2's page already explained this correctly.
6. **L14 billing units.** These were UNVERIFIED and are a key compare column. Now verified from the providers' own
   pricing pages: EC2 per second for Linux On-Demand; GCE 1-minute minimum, then per second; CoreWeave per hour.
   Azure is still unknown.
7. **Dead URLs (5).** mlx (third-party, 410): claim kept UNVERIFIED, URL removed. docker: replaced with the working
   docs.docker.com/ai/model-runner/. coreweave and lambda-cloud: secondary press URLs removed; each claim still has
   another secondary source. risc-v: the DNS-dead PDF was replaced with github.com/riscv/riscv-profiles/releases
   (tag "RVA23 and RVB23 Profiles, Ratified", 2025-01-21). The 20 bot-blocked 403s (Intel, Arm, Phoronix, UXL,
   JEDEC, vulkan.org) are "unchecked", not dead; the claims behind them already carry SECONDARY/UNVERIFIED levels.
8. **Smaller fixes.** I removed the cross-layer alternative on ggml (it listed MLX, which is L10). I normalised
   `vendor:` to display names on 32 pages ("nvidia"/"NVIDIA", "aws"/"AWS" were mixed), so vendor pages can group
   cleanly. I fixed "called by" cells in the L11 table that I had first written from memory.

## Confusions resolved (placement)
- Triton language (L11, `triton-lang`) vs Triton Inference Server (L8): both pages say so, and the L11 layer page
  says so too.
- TensorRT (L10) vs TensorRT-LLM (L8); MLX (L10) vs MLX-LM (L8); ggml (L11) vs llama.cpp (L8) vs GGUF (L9): each is
  stated in the first paragraphs and in the layer pages' "what does not belong".
- CUDA split across layers: language, compiler and runtime at L12; cuBLAS/cuDNN/NCCL at L11; kernel driver at L13
  (nvidia-gpu-driver); PTX/SASS at L15. The cuda page has also_layers [L11] because the toolkit ships the libraries.
- Metal vs MPS vs MLX: Metal plus MPS/MPSGraph is L12 (also L11 for the MPS kernels); MLX is L10.
- Apple silicon (L16) vs arm64 (L15); DGX Spark placed at L16 as hardware (a desktop machine, also mentioned on L14).
- Firecracker and gVisor (L13) vs the sandbox services built on them (E2B, Daytona at L5; Modal at L14+L5).

## Weak pages (still mostly SECONDARY)
- **core-ml**: Apple docs need JavaScript, so hardware dispatch and formats remain UNVERIFIED.
- **tensorflow**: role, backends and formats are from background knowledge. "Reduced investment" is unknown; no
  official statement was found.
- **vulkan, opencl, sycl-oneapi, webgpu, x86-64, arm64, risc-v**: their primary sites return 403 to scripts. The
  Arm licensing model (core vs architecture licence) is UNVERIFIED. The RISC-V matrix extension status is unknown.
- **metal**: the MSL -> AIR path and closed-source status are UNVERIFIED.
- **azure-vms**: billing unit and hypervisor unknown. **coreweave**: node isolation unknown.
- **L16 pages**: TDP and process node are missing for TPU, Trainium, Gaudi 3 and Blackwell on the vendor pages that
  were read.

## Notes for the overall lead
- The researcher environment for s1 and s3 had no page-fetch tool. Their curl calls were blocked or needed
  approval, so they worked from WebSearch snippets. s2, s4 and s5 could fetch. Other areas may have the same
  split; check evidence levels per researcher.
- Unauthenticated api.github.com is rate-limited from this host (shared IP). `gh api` works and is the fastest way
  to verify versions and licences.
- **Wikilinks inside tables.** My pages use the plain `[[path|Name]]` form (as page-format.md shows), including
  inside table cells. Some other areas escape it as `[[path\|Name]]`. The link-check one-liner reports the escaped
  form as broken, while some renderers (Obsidian) need the escape inside tables. Decide on one convention for the
  site's renderer.
- Spend: 5 Sonnet researchers ($0.69, $1.09, $0.55, $1.22, $1.64) and 1 Haiku URL checker ($0.01).

## Follow-ups
- Re-verify the bot-blocked sources (Intel SDM, Arm A-profile, vulkan.org, UXL Foundation, JEDEC) with a browser-based
  fetch. Then upgrade arm64, x86-64, sycl-oneapi and hbm rows.
- Optional pages worth writing next: litert, apache-tvm, miopen/rocBLAS (as one AMD libraries page),
  nvidia-gpu-operator, kata-containers, slurm, nebius, amd-ryzen-ai-max, and an AMD GPU ISA page for L15.
- On EC2, the Trn3 instance family's chip was not captured; add it when the instance-type page is re-read.
- Azure billing granularity, and the GCE/Azure hypervisor names.
- TensorRT 10.x -> 11.x changes, which were not read.
