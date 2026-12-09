# Report: area-compute-s1 (L10 frameworks), 2026-12-08

## Pages written (wiki/ai-stack/products/)
pytorch, jax, tensorflow, onnx-runtime, mlx, tensorrt, xla, openvino, executorch, core-ml (all 10, new files).

## Method and big caveat
This session had no page-fetch tool: Bash network commands (curl, gh) were blocked or needed approval, and I was not allowed to spawn the web-fetch agent. Everything came from WebSearch result summaries. So almost nothing is VERIFIED. Facts found in search summaries are marked SECONDARY; claims from background knowledge (backends, licences, formats) are marked UNVERIFIED. No page says "not supported" because of a failed fetch.

## Version facts found (all SECONDARY)
PyTorch 2.15.0 (blog 2026-10-28); JAX 0.11.0 (2026-07-16), 0.11.1 Aug 2026, 0.11.2 tag exists; TensorFlow 2.21.0 (2026-03-04); ONNX Runtime 1.26.0 (2026-05-08); MLX 0.32.4 (PyPI mirror 2026-10-14; releasebot says 0.32.2); TensorRT 10.16.1 (date unknown); OpenVINO 2026.4 (2026-09-16); ExecuTorch 1.0 GA 2025-10-22 (later versions unknown); coremltools 9.0 (2025-11-10, newer unconfirmed); XLA has no versions.

## Sources that failed / not read
All github.com/.../releases pages, docs.jax.dev, onnxruntime.ai docs, ml-explore docs, docs.pytorch.org/executorch, developer.apple.com/documentation/coreml, github.com/NVIDIA/TensorRT (licence of open-source parts), github.com/openxla/xla: listed by search but never opened.

## Gaps
- TensorFlow reduced-investment announcement: none found; status "unknown" (2.21 post only lists narrow support commitments).
- MLX CUDA backend: exists (SECONDARY, PyPI/release notes); feature coverage unknown.
- TensorRT licence split, ExecuTorch/PyTorch exact licence text, PyTorch Foundation governance page: not read.
- Many licence fields in frontmatter are from background knowledge.
- Layer page l10-ml-framework and neighbour pages were not checked to exist; wikilinks follow the allowed slug list.

## Follow-ups
- Re-run with a fetch tool to upgrade SECONDARY/UNVERIFIED rows to VERIFIED (release pages first).
- Check whether PyTorch 2.16 or JAX 0.12 have shipped by now.
- LiteRT and OpenVINO Model Server deserve their own pages.
