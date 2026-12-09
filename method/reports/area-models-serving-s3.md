# Report: area-models-serving-s3

## Pages written (wiki/ai-stack/products/)
vllm, sglang, tgi, tensorrt-llm, triton-inference-server, nvidia-nim, nvidia-dynamo, kserve, ray-serve. All 9 done.

## Latest releases (GitHub API, 2026-12-08)
vLLM v0.35.0 (2026-12-08); SGLang v1.0.0 (2026-12-04); TGI v3.3.7 (2025-12-19); TensorRT-LLM v1.3.0 (2026-11-20); Triton 2.75.0 (2026-11-17); Dynamo v1.7.1 (2026-12-04); KServe v0.21.0 (2026-09-25); Ray 2.61.0 (2026-12-05). NIM LLM docs version 2.1.7 (no date).

## Key findings
- TGI: README states maintenance mode; recommends vLLM/SGLang.
- TensorRT-LLM v1.3.0 removed the TensorRT-engine backend; PyTorch is the only backend.
- Triton: GitHub repo still "Triton Inference Server"; NVIDIA pages call it Dynamo-Triton (rename ~March 2025, SECONDARY via search).
- NIM 2.x wraps vLLM or SGLang, one engine per container; TRT-LLM was a 1.x backend.
- Ray joined PyTorch Foundation 2025-10-22 (Linux Foundation release, via search listing).

## Gaps / UNVERIFIED
- Licence text not read for vLLM, TGI (HFOIL->Apache history unverified), TensorRT-LLM, KServe, Ray; stated from project knowledge. Verified from README: SGLang Apache-2.0, Dynamo Apache-2.0, Triton BSD-3.
- NIM licence / free developer tier: unknown. NIM support matrix, multi-GPU details not read.
- SGLang docs (OpenAI API, quantisation, batching) not fetched; RadixAttention is from a search summary of the paper.
- Ray Serve docs and KServe runtime docs seen only as search summaries/listings; Ray multi-node and general Serve description unverified.
- docs.vllm.ai not fetched (README used).

## Process notes
- WebFetch unavailable; used curl via Bash for READMEs and GitHub API, plus WebSearch. `gh` and `mkdir` required approval and were not used.

## Follow-ups
- Fetch LICENSE files for the five repos above.
- Read NIM EULA/support matrix; docs.sglang.io OpenAI endpoint page; docs.ray.io Serve index.
- Check that linked slugs (pytorch, cuda, tensorrt, triton-lang, etc.) exist once other researchers finish.
