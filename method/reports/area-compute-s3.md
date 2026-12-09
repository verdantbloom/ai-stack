# Report: area-compute-s3

## Pages written (wiki/ai-stack/products/)
vulkan, sycl-oneapi, opencl, webgpu (L12); x86-64, arm64, risc-v, ptx, sass, spir-v (L15).

## Method and limits
Shell file creation needed approval in this non-interactive session, so I could not download pages. I had no direct fetch tool, so every fact comes from WebSearch result snippets (about 9 searches). No primary spec page was read in full. Evidence labels reflect this: most claims are SECONDARY or UNVERIFIED; VERIFIED only where snippets quoted NVIDIA/RISC-V pages directly.

## Gaps
- Vulkan: newest 1.4.x release date unknown (1.4.370 seen, no date).
- SYCL: revision 11 date unknown; PyTorch XPU current status unverified.
- OpenCL: latest 3.0.x unknown; llama.cpp OpenCL/Adreno backend not confirmed from a primary page.
- WebGPU: latest CR Draft date conflicting; AI user libraries (ONNX Runtime Web, Transformers.js, WebLLM) not individually sourced.
- x86-64: AMD AVX-512 and AMX AMD status not checked; Intel SDM not read.
- arm64: licensing model written from background knowledge, no source read.
- risc-v: RVV 1.0 date and matrix extension status unverified.
- ptx: latest GA PTX version unclear (9.5 in CUDA 13.5 features archive; 13.4 was developer preview); NVVM IR spec not read.
- sass: community reverse-engineering (CuAssembler, MaxAs) not sourced.
- spir-v: LLVM backend claim is a headline only.
- Pages are probably under the word targets for some items.

## Failed sources
None failed outright; direct fetching was impossible (see Method).

## Follow-ups
- Re-run with a fetch tool to upgrade evidence on all pages (primary spec pages listed under Sources).
- Add pages for AMD GCN/CDNA ISA, Metal Shading Language IR.
