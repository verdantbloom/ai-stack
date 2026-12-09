# Researcher brief: area-compute-s1 (L10 ML frameworks / graph runtimes)

You are researcher area-compute-s1 for the AI Stack wiki, area area-compute. Working dir:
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

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license,
maturity, vendor); first paragraph = what it is, who runs it (operated_by), what it is NOT; a "Where it sits" block;
a Capabilities table of 5-9 rows (capability | detail | evidence | source); "Limits and gotchas"; "Run it locally?";
"Sources" (3-6 URLs, primary first). Maturity carries a date and source. Check the product's CURRENT name, owner
and status as of December 2026 (renames, acquisitions, deprecations are common; say so on the page, keep the slug).
If a product cannot be confirmed from a primary source, write a short stub that says so. "Alternatives" lists
same-layer (L10) products only. A vendor is never a peer of a product.

For every L10 page, include in Capabilities: role (training+inference / inference-only / compiler), hardware
backends (CUDA/ROCm/Metal/CPU/TPU/NPU...), graph format in (Python eager, StableHLO, ONNX, TorchScript/torch.export,
SavedModel, .pte, .mlpackage...), latest version + release date (from the GitHub releases page or official
release notes), license. Frontmatter: layer L10, role framework, operated_by local (or self-hosted), license as the
open licence name e.g. "open-source (BSD-3-Clause)" or "proprietary", vendor = organisation name.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else is plain text:
- layers: l8-inference-server, l9-model-artifact, l10-ml-framework, l11-kernels-libraries, l12-gpu-runtime-compiler,
  l16-silicon-hardware
- products: pytorch, jax, tensorflow, onnx-runtime, mlx, tensorrt, xla, openvino, executorch, core-ml (your slice);
  cublas, cudnn, flashattention, triton-lang, cutlass, ggml, onednn, nccl, cuda, rocm, metal, vulkan, webgpu,
  google-tpu, apple-silicon, nvidia-h100 (neighbours); vllm, sglang, tensorrt-llm, mlx-lm, llama-cpp,
  triton-inference-server, onnx, safetensors, hugging-face-hub (other layers, L8/L9).

Items (work in this order; slug | product | layer | also_layers | pin down | starting URLs):
1. pytorch | PyTorch | L10 | [] | PyTorch Foundation (Linux Foundation) governance; eager + torch.compile (TorchDynamo,
   TorchInductor generating Triton kernels -> say triton-lang is L11); backends CUDA/ROCm/MPS/XPU/CPU; latest 2.x |
   https://github.com/pytorch/pytorch/releases , https://pytorch.org/docs/stable/torch.compiler.html
2. jax | JAX | L10 | [] | Google; traces Python to jaxpr -> StableHLO -> XLA (link xla); TPU/GPU/CPU; latest version |
   https://github.com/jax-ml/jax/releases , https://docs.jax.dev/
3. tensorflow | TensorFlow | L10 | [] | Google; Keras 3 multi-backend relation; status/activity in 2025-2026 (any
   announced reduced investment? source it or say unknown); TF Lite renamed LiteRT (separate product, plain text) |
   https://github.com/tensorflow/tensorflow/releases
4. onnx-runtime | ONNX Runtime | L10 | [] | Microsoft; inference (and training) engine for ONNX graphs; execution
   providers (CUDA, TensorRT, DirectML, OpenVINO, CoreML, QNN, WebGPU...); ONNX format is L9 (slug onnx) |
   https://github.com/microsoft/onnxruntime/releases , https://onnxruntime.ai/docs/execution-providers/
5. mlx | MLX | L10 | [] | Apple ml-explore; array framework for Apple silicon, unified memory, lazy eval; CUDA
   backend status (verify); vs MLX-LM (L8, slug mlx-lm) | https://github.com/ml-explore/mlx/releases ,
   https://ml-explore.github.io/mlx/
6. tensorrt | NVIDIA TensorRT | L10 | [] | NVIDIA SDK: optimizer + runtime for NVIDIA GPUs, takes ONNX, builds
   engines; license (proprietary SDK; open-source parts on GitHub - say which); NOT TensorRT-LLM (L8) |
   https://docs.nvidia.com/deeplearning/tensorrt/latest/ , https://github.com/NVIDIA/TensorRT
7. xla | XLA (OpenXLA) | L10 | [] | role compiler; OpenXLA project; StableHLO input; used by JAX, TensorFlow,
   PyTorch/XLA; backends TPU/GPU/CPU | https://openxla.org/xla , https://github.com/openxla/xla
8. openvino | OpenVINO | L10 | [] | Intel toolkit; inference on Intel CPU/GPU/NPU; model formats in; latest 2025.x/2026.x
   | https://github.com/openvinotoolkit/openvino/releases , https://docs.openvino.ai/
9. executorch | ExecuTorch | L10 | [] | PyTorch on-device runtime; .pte format; delegates (XNNPACK, Core ML, QNN,
   Vulkan, MPS); 1.0 GA status + date | https://github.com/pytorch/executorch/releases , https://docs.pytorch.org/executorch/
10. core-ml | Core ML | L10 | [] | Apple framework, proprietary, on-device inference on CPU/GPU/Neural Engine;
    coremltools (open-source BSD-3) converts PyTorch -> .mlpackage; operated_by local |
    https://developer.apple.com/documentation/coreml , https://github.com/apple/coremltools

Budget is tight (cap $3.5): at most ~6 fetches per product. Write each page as soon as you have enough for it, then
go to the next; do not hold pages back to the end. Finish with reports/area-compute-s1.md (pages written, sources
that failed, gaps). Your final reply: the report text.
