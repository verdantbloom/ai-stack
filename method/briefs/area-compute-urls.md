# URL checker brief: area-compute-urls

You are the URL checker for area-compute of the AI Stack wiki. Working dir: <workdir>.
Do the work yourself (never start agents, never use the Task tool). One plain command per Bash call (no `;`, `&&`,
pipes, `2>&1`). You must NOT edit any wiki page. You write exactly one file: reports/area-compute-urls.md.

## Files to check
wiki/ai-stack/products/<slug>.md for these slugs:
pytorch jax tensorflow onnx-runtime mlx tensorrt xla openvino executorch core-ml cublas cudnn flashattention
triton-lang cutlass ggml onednn nccl cuda rocm metal vulkan sycl-oneapi opencl webgpu nvidia-gpu-driver
nvidia-container-toolkit linux-kernel docker kubernetes firecracker gvisor aws-ec2 google-compute-engine azure-vms
coreweave lambda-cloud runpod modal x86-64 arm64 risc-v ptx sass spir-v nvidia-h100 nvidia-blackwell amd-instinct
google-tpu aws-trainium apple-silicon hbm intel-gaudi nvidia-rubin dgx-spark

## Method
Run ONE python3 command (use `python3 -I -c "..."`) that:
1. reads each file above, extracts every URL with the regex `https?://[^\s|)<>\]"'`,]+`, strips a trailing `.` or `;`,
   and de-duplicates per file;
2. requests each unique URL once (cache results across files) with urllib.request, method GET, header
   User-Agent "Mozilla/5.0", timeout 15 s, following redirects; records the final HTTP status (HTTPError.code on
   error, or "ERR <short reason>" on network failure/timeout);
3. prints only the non-200 rows as `file | URL | code`, then a total count of URLs checked.
If the single command would exceed the Bash timeout, split the slug list into 2-3 runs (set the Bash timeout to
600000).

## Report: reports/area-compute-urls.md
- Header with date 2026-12-08 and the number of URLs checked.
- Table of non-200 results: file | URL | code | class, where class is:
  - "dead" for 404/410 and DNS failures,
  - "unchecked (bot-blocked)" for 401/403/429 and Cloudflare-style blocks,
  - "error" for timeouts/5xx/other.
- A short list of the dead URLs grouped by file (this is what the area lead acts on).
Your final reply: the report text.
