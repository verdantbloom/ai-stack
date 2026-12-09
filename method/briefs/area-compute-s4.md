# Researcher brief: area-compute-s4 (L13 drivers / OS / containers / sandboxes + hyperscaler L14)

You are researcher area-compute-s4 for the AI Stack wiki, area area-compute. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (never start agents, never use the Task tool). One plain command per Bash call (no `;`,
`&&`, pipes). Write only inside wiki/ai-stack/products/ and reports/. Primary sources first (vendor docs, GitHub
repos, release notes, design docs). Every claim gets a source URL + access date 2026-12-08 and an evidence level:
VERIFIED (read in a primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc),
UNVERIFIED (source failed/404 - never write "not supported" because a page failed). Never invent a product,
feature, version or date; write "unknown". Public information only. No marketing adjectives. No prices unless from
the provider's pricing page with the date.

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license,
maturity, vendor); first paragraph = what it is, who runs it, what it is NOT; a "Where it sits" block; a
Capabilities table of 5-9 rows (capability | detail | evidence | source); "Limits and gotchas"; "Run it locally?";
"Sources" (3-6 URLs, primary first). Maturity carries a date and source. "Alternatives" lists same-layer products only.

L13 pages: role os-infra; operated_by self-hosted or local. Isolation pages (docker, gvisor, firecracker): state the
isolation model (shared host kernel + namespaces/cgroups; user-space kernel intercepting syscalls; KVM microVM),
and who uses them for AI agent / code sandboxes WITH a source (e.g. E2B on Firecracker, Modal on gVisor, AWS
Lambda on Firecracker, Google Cloud Run gVisor) - only claims you can source.
L14 pages (aws-ec2, google-compute-engine, azure-vms, coreweave): role compute; operated_by provider-managed;
license proprietary. Capabilities: billing unit, GPU instance families with which GPU (ONLY from the provider's own
instance-type pages, e.g. EC2 P5 = H100, P6 = B200; GCE A3/A4; Azure ND H100 v5 / ND GB200 v6), accelerator
instances (Trainium/Inferentia, TPU on GCE is via Cloud TPU - say so), isolation (Nitro hypervisor etc.), notable AI
features (capacity blocks, cluster networking EFA/InfiniBand). CoreWeave: Kubernetes-native GPU cloud; status as a
public company (IPO 2025) and any acquisitions (e.g. Weights & Biases) with source.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else is plain text:
- layers: l5-tools-services, l8-inference-server, l12-gpu-runtime-compiler, l13-driver-os-container,
  l14-compute-infrastructure, l16-silicon-hardware
- products: nvidia-gpu-driver, nvidia-container-toolkit, linux-kernel, docker, kubernetes, firecracker, gvisor,
  aws-ec2, google-compute-engine, azure-vms, coreweave (your slice); cuda, rocm, lambda-cloud, runpod, modal,
  nvidia-h100, nvidia-blackwell, amd-instinct, google-tpu, aws-trainium, intel-gaudi (neighbours); e2b, daytona
  (L5 sandboxes), kserve, vllm (L8).

Items (work in this order; slug | product | layer | also_layers | pin down | starting URLs):
1. nvidia-gpu-driver | NVIDIA GPU driver (open kernel modules + proprietary user-space) | L13 | [] | open-gpu-kernel-
   modules (MIT/GPL dual) vs proprietary user-mode driver (libcuda etc.); open modules default from which branch
   (R560?) and required for Blackwell; Nouveau/NOVA (plain text) | https://github.com/NVIDIA/open-gpu-kernel-modules ,
   https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/
2. nvidia-container-toolkit | NVIDIA Container Toolkit | L13 | [] | how a container sees the GPU: libnvidia-container,
   runtime hook, CDI; docker --gpus; Kubernetes device plugin / GPU Operator (plain text) |
   https://github.com/NVIDIA/nvidia-container-toolkit , https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/
3. linux-kernel | Linux kernel | L13 | [] | GPL-2.0; AI-relevant: DRM/accel subsystem (drivers/accel, e.g. Intel NPU
   ivpu, AMD XDNA amdxdna, Habana), amdgpu/amdkfd, HMM, cgroups; latest stable version + date |
   https://www.kernel.org/ , https://docs.kernel.org/accel/introduction.html
4. docker | Docker (Engine + containerd/runc) | L13 | [] | Docker Inc; Engine Apache-2.0, Docker Desktop proprietary;
   Docker Model Runner and MCP Toolkit are AI features (Model Runner is L8-ish: mention as plain text);
   isolation = namespaces/cgroups shared kernel | https://docs.docker.com/ , https://github.com/moby/moby
5. kubernetes | Kubernetes | L13 | [] | CNCF; GPU via device plugins; Dynamic Resource Allocation (DRA) GA version
   (verify 1.34?); latest release + date; AI conformance program (verify) | https://kubernetes.io/releases/ ,
   https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/
6. firecracker | Firecracker | L13 | [] | AWS, Apache-2.0, KVM microVM; used by AWS Lambda/Fargate; E2B uses it
   (source); no GPU passthrough? (verify) | https://github.com/firecracker-microvm/firecracker ,
   https://firecracker-microvm.github.io/
7. gvisor | gVisor | L13 | [] | Google, Apache-2.0, user-space kernel (Sentry), runsc OCI runtime; GPU support
   (nvproxy); who uses it (GKE Sandbox, Cloud Run, Modal - source each) | https://gvisor.dev/docs/ ,
   https://github.com/google/gvisor
8. aws-ec2 | Amazon EC2 (GPU and accelerator instances) | L14 | [] | https://aws.amazon.com/ec2/instance-types/ ,
   https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html
9. google-compute-engine | Google Compute Engine (GPU machines) | L14 | [] |
   https://cloud.google.com/compute/docs/gpus , https://cloud.google.com/compute/docs/accelerator-optimized-machines
10. azure-vms | Azure Virtual Machines (GPU sizes) | L14 | [] |
    https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview
11. coreweave | CoreWeave | L14 | [] | https://docs.coreweave.com/ , https://www.coreweave.com/

Budget is tight (cap $3.5): at most ~5 fetches per product. Write each page as soon as you have enough for it, then
go to the next; do not hold pages back to the end. Finish with reports/area-compute-s4.md (pages written, sources
that failed, gaps). Your final reply: the report text.
