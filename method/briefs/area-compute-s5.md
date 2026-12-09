# Researcher brief: area-compute-s5 (GPU clouds L14 + silicon L16)

You are researcher area-compute-s5 for the AI Stack wiki, area area-compute. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (never start agents, never use the Task tool). One plain command per Bash call (no `;`,
`&&`, pipes). Write only inside wiki/ai-stack/products/ and reports/. Primary sources first (vendor product pages,
datasheets, docs). Every claim gets a source URL + access date 2026-12-08 and an evidence level: VERIFIED (read in a
primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED (source failed/404 -
never write "not supported" because a page failed). Never invent a product, feature, version or date; write
"unknown". Public information only. No marketing adjectives. No prices unless from the provider's pricing page,
with the date.

Per page: 350-700 words (L16 pages may be 250-500); frontmatter with all 8 keys (title, layer, also_layers, role,
operated_by, license, maturity, vendor); first paragraph = what it is, who runs/sells it, what it is NOT; a "Where
it sits" block; a Capabilities table of 5-9 rows (capability | detail | evidence | source); "Limits and gotchas";
"Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity carries a date and source. "Alternatives" lists
same-layer products only.

L14 pages (role compute, operated_by provider-managed, license proprietary): billing unit, GPU types offered (from
the provider's own pages), isolation model (VM / container / bare metal / gVisor...), notable AI features. Modal is
L14 with also_layers [L5] (it has a Sandboxes API for agent code execution; say so with source).
L16 pages (role hardware): specs (memory size + type, bandwidth, TDP, process/packaging) ONLY from vendor
datasheets/product pages; software stack it needs (L12: CUDA, ROCm, Neuron SDK, XLA...); where you can get it (L14
clouds / buy). operated_by: "local" for things you can buy and own (Apple silicon), "hybrid" for data-centre GPUs
sold and rented, "provider-managed" for cloud-only chips (TPU, Trainium). license proprietary. Roadmap items get
their announced status and date. Keep chip (L16) apart from ISA (L15).

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to these slugs (or pages you wrote); everything else is plain text:
- layers: l5-tools-services, l12-gpu-runtime-compiler, l13-driver-os-container, l14-compute-infrastructure,
  l15-isa-machine-code, l16-silicon-hardware
- products: lambda-cloud, runpod, modal, nvidia-h100, nvidia-blackwell, amd-instinct, google-tpu, aws-trainium,
  apple-silicon, hbm, intel-gaudi (your slice); aws-ec2, google-compute-engine, azure-vms, coreweave, cuda, rocm,
  metal, xla, jax, pytorch, mlx, gvisor, firecracker, kubernetes, arm64, x86-64, ptx (neighbours); e2b, daytona (L5).
  If you write the optional pages below, you may also link nvidia-rubin and dgx-spark.

Items (work in this order; slug | product | layer | also_layers | pin down | starting URLs):
1. lambda-cloud | Lambda (Lambda Cloud / GPU cloud) | L14 | [] | on-demand instances, 1-Click Clusters, GPU types;
   company status (IPO filing?) | https://lambda.ai/ , https://docs.lambda.ai/
2. runpod | RunPod | L14 | [] | Pods, Serverless endpoints, Instant Clusters; Secure vs Community cloud; billing
   per second? | https://docs.runpod.io/ , https://www.runpod.io/
3. modal | Modal | L14 | [L5] | serverless Python functions on GPUs, per-second billing, Sandboxes, gVisor isolation
   (source) | https://modal.com/docs , https://modal.com/docs/guide/sandbox
4. nvidia-h100 | NVIDIA H100 / H200 (Hopper) | L16 | [] | SXM vs PCIe vs NVL; HBM3 80 GB, H200 141 GB HBM3e; TDP;
   TSMC 4N; FP8 Transformer Engine | https://www.nvidia.com/en-us/data-center/h100/ ,
   https://www.nvidia.com/en-us/data-center/h200/
5. nvidia-blackwell | NVIDIA Blackwell (B200, GB200, B300/GB300) | L16 | [] | B200 HBM3e 192/180 GB, GB200 NVL72,
   Blackwell Ultra B300; FP4; NVLink 5 | https://www.nvidia.com/en-us/data-center/gb200-nvl72/ ,
   https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/
6. amd-instinct | AMD Instinct (MI300X/MI325X/MI350/MI355X; MI400 roadmap) | L16 | [] | HBM3/HBM3E sizes; CDNA 3/4;
   ROCm | https://www.amd.com/en/products/accelerators/instinct.html
7. google-tpu | Google Cloud TPU (v5e, v5p, Trillium v6e, Ironwood v7) | L16 | [] | cloud-only; XLA/JAX/PyTorch-XLA;
   Ironwood GA status + date | https://cloud.google.com/tpu/docs/system-architecture-tpu-vm ,
   https://cloud.google.com/tpu/docs
8. aws-trainium | AWS Trainium (Trn1, Trn2, Trainium3) and Inferentia (plain text) | L16 | [] | Neuron SDK; Trn2
   UltraServers; Trainium3 status | https://aws.amazon.com/ai/machine-learning/trainium/ ,
   https://awsdocs-neuron.readthedocs-hosted.com/
9. apple-silicon | Apple silicon (M-series: M4/M5 family) | L16 | [] | unified memory sizes (M4 Max / M3 Ultra up to
   512 GB? verify), Neural Engine, GPU; M5 neural accelerators in GPU (verify); runs Metal/MLX/Core ML |
   https://www.apple.com/newsroom/ , https://www.apple.com/mac-studio/specs/
10. hbm | HBM (High Bandwidth Memory: HBM3, HBM3E, HBM4) | L16 | [] | JEDEC standards (JESD238 HBM3, HBM4 JESD270-4
    published 2025? verify); makers SK hynix, Samsung, Micron; which accelerators use which | https://www.jedec.org/
11. intel-gaudi | Intel Gaudi 2 / Gaudi 3 | L16 | [] | HBM2e 128 GB on Gaudi 3; Ethernet RoCE; software stack
    (Intel Gaudi software / SynapseAI); current status + roadmap (Jaguar Shores / Crescent Island?) |
    https://www.intel.com/content/www/us/en/products/details/processors/ai-accelerators/gaudi.html
Optional if budget remains: nvidia-rubin (Vera Rubin, announced status + date), dgx-spark (GB10 desktop).

Budget is tight (cap $3.5): at most ~5 fetches per product. Write each page as soon as you have enough for it, then
go to the next; do not hold pages back to the end. Finish with reports/area-compute-s5.md (pages written, sources
that failed, gaps). Your final reply: the report text.
