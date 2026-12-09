# Report: area-compute-s4

## Pages written (wiki/ai-stack/products/)
nvidia-gpu-driver, nvidia-container-toolkit, linux-kernel, docker, kubernetes, firecracker, gvisor (L13);
aws-ec2, google-compute-engine, azure-vms, coreweave (L14). All 11 done.

## Sources read directly (primary)
- NVIDIA open-gpu-kernel-modules README; NVIDIA blog on R560 transition (open modules default, Blackwell requires open)
- NVIDIA Container Toolkit README, docs index, CDI page
- kernel.org releases.json (stable 7.3.8, 2026-12-06); docs.kernel.org accel intro
- moby README (Apache-2.0); moby latest release API (docker-v29.10.1, 2026-11-24)
- kubernetes.io releases (1.37.3, 2026-11-25); DRA page (stable v1.35, first v1.30)
- Firecracker README; E2B infra README (Firecracker per sandbox); gVisor README; GKE sandbox-pods and Cloud Run container-contract pages (gVisor)
- AWS EC2 accelerated instance list (ac.html); GCE accelerator-optimized machines; Azure VM sizes overview and ND GB200 v6 page; CoreWeave docs and homepage

## Search-snippet only (SECONDARY / not opened)
CNCF AI Conformance (31 platforms Mar 2026); Docker Model Runner / MCP Toolkit; E2B "no GPU" blog and Firecracker GPU passthrough; gVisor nvproxy GPU guide; Modal gVisor post; AWS Capacity Blocks docs; CoreWeave IPO and W&B acquisition coverage.

## Failed / empty sources
- GitHub API for Firecracker latest release: rate-limited (version unknown).
- Kubernetes tags API: empty result.
- AWS P5 product page: fetched empty.
- Azure ND-H100-v5 page: fetched but not parsed.
- Not fetched at all: Firecracker site, AWS/Azure/CoreWeave pricing, GCE gpus page, NVIDIA driver installation guide proper (only search snippets), docs.docker.com isolation page.

## Gaps
- Billing units for all four L14 providers; hypervisor/isolation detail for GCE, Azure, CoreWeave (EC2 only Nitro generation labels).
- AWS GPU mapping derived from table order in the accelerator column; Trn3 chip not captured; P7 Rubin families are listed in the AWS doc but their availability not checked.
- Kernel accel driver list (ivpu, Habana), amdgpu/amdkfd, HMM not sourced.
- Latest NVIDIA driver branch, container toolkit release, Firecracker release unknown.
- Docker Desktop licence not verified; Kubernetes licence not re-verified.
- gVisor version/licence not re-verified; Modal gVisor claim is vendor-authored.

## Follow-ups
- Read AWS/Azure/GCE pricing pages for billing units; GCE gpus page for isolation.
- Fetch CNCF ai-conformance repo for certified-platform list.
- Add pages for Kata Containers, containerd/runc, NVIDIA GPU Operator, Podman.
- Link-check: pages link to slugs outside the given list only as listed (e2b, modal, vllm, kserve etc. in brief).
