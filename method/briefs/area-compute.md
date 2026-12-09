# Area-lead brief: area-compute (L10 ML framework, L11 Kernels/libraries, L12 GPU runtime/compiler, L13 Driver/OS/container, L14 Compute infrastructure, L15 ISA/machine code, L16 Silicon)

You are an Opus AREA LEAD named `area-compute`. You MAY spawn agents (via spawn.sh only): exactly 5 Sonnet
researchers (cap 3.5 each) and 1 Haiku URL checker (cap 0.8). FIRST read briefs/area-common.md: it is the rest
of this brief (workflow, spawn/wait usage, researcher template, slug registry, link check).

## Your pages
- Layer pages (you write all seven, early, then fill the tables): layers/l10-ml-framework.md,
  l11-kernels-libraries.md, l12-gpu-runtime-compiler.md, l13-driver-os-container.md,
  l14-compute-infrastructure.md, l15-isa-machine-code.md, l16-silicon-hardware.md.
  - L10 = tensor/autograd frameworks and graph runtimes/compilers that execute a model graph (PyTorch, JAX,
    TensorFlow, ONNX Runtime, MLX, TensorRT, XLA, OpenVINO, ExecuTorch, Core ML). Columns: product, vendor,
    license, role (training+inference / inference-only / compiler), hardware backends, graph format in, latest
    version + date.
  - L11 = the libraries of hand-tuned or generated kernels that frameworks call (cuBLAS, cuDNN, FlashAttention,
    Triton language, CUTLASS, ggml, oneDNN, NCCL). Columns: library, vendor, license, what it implements, target
    hardware, called by (which L10/L8).
  - L12 = the GPU programming model, its compiler and runtime (CUDA, ROCm/HIP, Metal, Vulkan, SYCL/oneAPI,
    OpenCL, WebGPU). Columns: runtime, vendor, hardware, languages, compiler + IR (NVVM/PTX, LLVM AMDGPU, MSL/AIR,
    SPIR-V), open or proprietary, who uses it in AI.
  - L13 = kernel-mode drivers, the OS, container and sandbox runtimes, cluster schedulers. Sub-kind tables
    (drivers; container/sandbox isolation: Docker, gVisor, Firecracker; orchestration: Kubernetes).
  - L14 = machines you rent or own: hyperscaler instances, GPU clouds, serverless GPU, desktops. Columns:
    product, vendor, sub-kind, billing unit, GPU types offered (with source), isolation, notable AI features.
  - L15 = ISAs and code levels: x86-64 (AVX-512, AMX), AArch64 (NEON, SVE, SME), RISC-V (RVV), NVIDIA PTX
    (virtual ISA) -> SASS (machine code), SPIR-V. Explain the lowering chain: Python -> framework graph -> kernel
    source (CUDA C++/Triton) -> IR (LLVM/NVVM) -> PTX -> SASS -> GPU; and the CPU path.
  - L16 = chips and their supply chain parts: GPUs/accelerators, custom ASICs, Apple silicon, memory (HBM).
    Columns: product, vendor, kind, memory, process/packaging (only if sourced), software stack it needs (L12),
    where you can get it (L14).
- Product pages: the area-compute lists in the registry (CORE 53; aim 53-56 pages. This is the largest area:
  the two lowest layers and L11/L15 pages may be short, 250-450 words; give each researcher 9-11 items).
- Compare pages (you write them): compare/gpu-runtimes.md (CUDA vs ROCm vs Metal vs Vulkan vs SYCL vs OpenCL vs
  WebGPU), compare/ai-accelerators.md (L16 only), compare/gpu-clouds.md (L14 only), compare/ml-frameworks.md
  (L10 only), compare/sandbox-isolation.md (Docker vs gVisor vs Firecracker; L13 only) if budget allows.

## Suggested slices (5 researchers)
1. L10 frameworks: pytorch, jax, tensorflow, onnx-runtime, mlx, tensorrt, xla, openvino, executorch, core-ml
2. L11 + L12: cublas, cudnn, flashattention, triton-lang, cutlass, ggml, onednn, nccl, cuda, rocm, metal
3. L12 rest + L15: vulkan, sycl-oneapi, opencl, webgpu, x86-64, arm64, risc-v, ptx, sass, spir-v
4. L13 + L14: nvidia-gpu-driver, nvidia-container-toolkit, linux-kernel, docker, kubernetes, firecracker,
   gvisor, aws-ec2, google-compute-engine, azure-vms, coreweave
5. L14 rest + L16: lambda-cloud, runpod, modal, nvidia-h100, nvidia-blackwell, amd-instinct, google-tpu,
   aws-trainium, apple-silicon, hbm, intel-gaudi (+ opt nvidia-rubin, dgx-spark)

## Things to pin down (typical confusions in this area)
- Triton language (OpenAI's Python DSL for GPU kernels, L11, slug triton-lang) vs Triton Inference Server
  (NVIDIA, L8, other area). TensorRT (L10) vs TensorRT-LLM (L8, other area). MLX (L10) vs MLX-LM (L8, other area).
  ggml (L11) vs llama.cpp (L8) vs GGUF (L9).
- CUDA is several things: the language extension + compiler (nvcc/NVVM), the runtime/driver API, and the library
  family (cuBLAS, cuDNN are L11). Put each part on its layer. PTX is a virtual ISA; SASS is the real, largely
  undocumented machine code: say what is and is not publicly documented, with sources.
- ROCm vs HIP vs the open AMD kernel driver; Metal vs MPS vs MLX; Vulkan compute as used by llama.cpp / ncnn.
- GPU driver: the open-source NVIDIA kernel modules vs the proprietary user-space; container toolkit (how a
  container sees the GPU). Firecracker vs gVisor vs plain containers: isolation model, who uses them for agent
  sandboxes (with source).
- L14: instance families with which GPU, from the provider's own instance-type pages only; no prices unless
  from the pricing page with date. Modal is L14 also L5 (sandboxes).
- L16: specs (memory, TDP, process) only from vendor datasheets/product pages; roadmap items (Rubin etc.) marked
  with their announced status and date. Keep ISA (L15) apart from the chip (L16): Apple silicon is L16, arm64 is
  L15.
- Hardware and ISA pages use the product-page format too: role hardware / compute / runtime / library /
  framework / os-infra; operated_by is "local", "self-hosted", "provider-managed" or "hybrid" by how a user gets
  it; license proprietary or the open licence; for an ISA name the licensing model in the first paragraph.

## Acceptance
7 layer pages, >=53 product pages with full frontmatter, >=3 compare pages, link check clean for your pages,
reports/area-compute.md written (and reports/area-compute-urls.md by the Haiku agent).
