# URL check: area-compute (2026-12-08)

- Files checked: 55 of 55 listed slugs (all present under wiki/ai-stack/products/)
- Unique URLs checked: 265 (GET, User-Agent "Mozilla/5.0", 15 s timeout, redirects followed)
- Non-200 results: 31 (5 dead, 20 unchecked/bot-blocked, 6 error)
- Method note: one python3 -I run; requests were parallelised with a 16-thread pool to stay within the timeout. Each unique URL was requested once and cached across files.

## Non-200 results

| file | URL | code | class |
|---|---|---|---|
| products/mlx.md | https://www.mintlify.com/ml-explore/mlx/api/cuda | 410 | dead |
| products/docker.md | https://docs.docker.com/ai/model-runner/setup | 404 | dead |
| products/coreweave.md | https://www.aol.com/news/nvidia-backed-cloud-firm-coreweave-080719515.html | 404 | dead |
| products/lambda-cloud.md | https://techstackipo.com/ipo/lambda | 404 | dead |
| products/risc-v.md | https://developer.riscv.org/pdf/rva23-profile.pdf | ERR gaierror (DNS: no address for hostname) | dead |
| products/tensorflow.md | https://www.marktechpost.com/2026/03/06/google-launches-tensorflow-2-21-and-litert-faster-gpu-performance-new-npu-acceleration-and-seamless-pytorch-edge-deployment-upgrades/ | 403 | unchecked (bot-blocked) |
| products/openvino.md | https://phoronix.com/news/intel-openvino-2026.0-released | 403 | unchecked (bot-blocked) |
| products/executorch.md | https://developer.arm.com/community/arm-community-blogs/b/ai-blog/posts/executorch-1-0-is-here-and-with-sme2-optimizations-through-kleidiai | 403 | unchecked (bot-blocked) |
| products/onednn.md | https://www.uxlfoundation.org | 403 | unchecked (bot-blocked) |
| products/vulkan.md | https://www.vulkan.org/ | 403 | unchecked (bot-blocked) |
| products/vulkan.md | https://phoronix.com/news/Vulkan-1.4.370 | 403 | unchecked (bot-blocked) |
| products/vulkan.md | https://mail.phoronix.com/news/Vulkan-1.3.255 | 403 | unchecked (bot-blocked) |
| products/vulkan.md | https://www.phoronix.com/news/Vulkan-1.4.359 | 403 | unchecked (bot-blocked) |
| products/sycl-oneapi.md | https://uxlfoundation.org/specifications/oneapi/technical-overview/ | 403 | unchecked (bot-blocked) |
| products/sycl-oneapi.md | https://www.intel.com/content/www/us/en/developer/tools/oneapi/overview.htm | 403 | unchecked (bot-blocked) |
| products/sycl-oneapi.md | https://www.intel.com/content/www/us/en/developer/articles/technical/sycl-applications-using-oneapi-and-latest-hardware.html | 403 | unchecked (bot-blocked) |
| products/sycl-oneapi.md | https://uxlfoundation.org/ | 403 | unchecked (bot-blocked) |
| products/coreweave.md | https://www.constellationr.com/index.php/insights/news/coreweaves-ipo-what-you-need-know | 403 | unchecked (bot-blocked) |
| products/lambda-cloud.md | https://techcrunch.com/2026/10/06/ai-computing-startup-lambda-to-raise-4b-ahead-of-planned-ipo | 403 | unchecked (bot-blocked) |
| products/x86-64.md | https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html | 403 | unchecked (bot-blocked) |
| products/arm64.md | https://developer.arm.com/Architectures/A-Profile%20Architecture | 403 | unchecked (bot-blocked) |
| products/amd-instinct.md | https://www.phoronix.com/news/AMD-Instinct-MI455X-Helios | 403 | unchecked (bot-blocked) |
| products/google-tpu.md | https://www.constellationr.com/index.php/insights/news/google-clouds-ironwood-ready-general-availability | 403 | unchecked (bot-blocked) |
| products/hbm.md | https://www.jedec.org/ | 403 | unchecked (bot-blocked) |
| products/intel-gaudi.md | https://www.intel.com/content/www/us/en/products/details/processors/ai-accelerators/gaudi.html | 403 | unchecked (bot-blocked) |
| products/xla.md | https://openxla.org/xla/gpu_architecture | 500 | error |
| products/mlx.md | https://simple-repository.app.cern.ch/project/mlx | ERR TimeoutError (read timed out) | error |
| products/core-ml.md | https://simple-repository.app.cern.ch/project/coremltools | ERR TimeoutError (read timed out) | error |
| products/x86-64.md | https://fuse.wikichip.org/?p=3600 | ERR ConnectionRefusedError | error |
| products/hbm.md | https://www.businesswire.com/news/home/20220127005320/en/JEDEC-Publishes-HBM3-Update-to-High-Bandwidth-Memory-HBM-Standard | ERR TimeoutError (read timed out) | error |
| products/hbm.md | https://businesswire.com/news/home/20250416843598/en/ | ERR TimeoutError (read timed out) | error |

## Dead URLs by file (for the area lead)

- products/mlx.md: https://www.mintlify.com/ml-explore/mlx/api/cuda (410)
- products/docker.md: https://docs.docker.com/ai/model-runner/setup (404)
- products/coreweave.md: https://www.aol.com/news/nvidia-backed-cloud-firm-coreweave-080719515.html (404)
- products/lambda-cloud.md: https://techstackipo.com/ipo/lambda (404)
- products/risc-v.md: https://developer.riscv.org/pdf/rva23-profile.pdf (DNS failure)

## Notes

- The 20 "unchecked (bot-blocked)" rows are 403s from sites that commonly block non-browser clients (Intel, Arm, UXL, Phoronix, Vulkan, JEDEC, news sites). They are UNVERIFIED, not dead. Check them in a browser before acting.
- The 6 "error" rows are one 500, four timeouts or refusals, and one connection refusal. Timeouts may be transient; retry before treating them as dead.
- The CERN simple-repository and businesswire timeouts may also be transient.

## Follow-ups

- Replace the five dead URLs above with a primary source (vendor docs or the GitHub repo), or remove the claim they support.
- Retry the six error URLs in a later run.
- Verify the 20 bot-blocked URLs by hand, or by a browser-based fetch, before marking their claims verified.
