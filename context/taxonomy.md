# Taxonomy: layers and flavors (draft; the lead may refine it and must record changes here)

## Layers (end user at the top, silicon at the bottom)
| id | layer | examples |
|---|---|---|
| L0 | End-user surface | chat apps, IDE plugins, voice, phone, Discord bots, CLI |
| L1 | Application / product | Claude.ai, ChatGPT, Cursor, Perplexity, Open WebUI, Hermes |
| L2 | Agent definition | system prompts, skills, AGENTS.md, policies, persona/eval packs |
| L3 | Orchestration SDK / framework | OpenAI Agents SDK, Google ADK, LangGraph, Claude Agent SDK, CrewAI, AutoGen, Semantic Kernel |
| L4 | Protocols / interop | MCP, A2A, OpenAPI tool specs, function-calling schemas, AG-UI |
| L5 | Tools and supporting services | web search, code sandboxes (E2B), browsers, vector DBs, memory stores, tracing backends |
| L6 | Managed agent platform | Bedrock AgentCore Runtime, Gemini Enterprise Agent Runtime, Claude Managed Agents, Azure AI Foundry Agent Service |
| L7 | Model API / gateway | Anthropic API, OpenAI API, Bedrock, Vertex, LiteLLM, OpenRouter |
| L8 | Inference server | vLLM, SGLang, TGI, llama.cpp server, Ollama, TensorRT-LLM, Triton |
| L9 | Model artifact | weights, tokenizers, quant formats (GGUF, AWQ, GPTQ), LoRA adapters, model families |
| L10 | ML framework / graph runtime | PyTorch, JAX, ONNX Runtime, MLX, TensorRT, XLA |
| L11 | Kernels / compute libraries | cuBLAS, cuDNN, FlashAttention, Triton (lang), CUTLASS, ggml |
| L12 | GPU runtime / compiler | CUDA, ROCm/HIP, Metal, Vulkan, SYCL/oneAPI, NVCC/PTX |
| L13 | Driver / OS / container | GPU drivers, Linux kernel, containers, Firecracker/gVisor sandboxes, Kubernetes |
| L14 | Compute infrastructure | cloud instances (EC2, GCE), serverless GPU (RunPod, Modal), bare metal, desktops |
| L15 | ISA / machine code | x86-64, ARM, RISC-V; PTX -> SASS; AMDGPU ISA |
| L16 | Silicon / hardware | H100/B200, MI300, TPU, Trainium, Apple M-series, NPUs, fabs, HBM |

## Flavor tags (on every product page)
- operated_by: provider-managed | self-hosted | local | hybrid
- role: app | format | sdk-framework | protocol | supporting-service | managed-platform | model-api | inference-server |
  model | framework | library | runtime | os-infra | compute | hardware
- license: open-source (name the licence) | open-weight | source-available | proprietary
- maturity: GA | beta | preview | deprecated | unknown (with date + source)
- vendor: the organisation (a vendor page groups its products by layer)

## Managed agent platform test (L6), from Pick-Your-AI cloud-agents docs/platform-comparison-scope.md
A product is L6 only with primary-doc evidence for all three: (1) provider operates an agent-specific execution
service (not just inference), (2) documented deploy/invoke/operate lifecycle of agents as service resources,
(3) at least one agent-ops facility beyond inference (sessions, agent identity, tool execution, tracing).
Missing evidence = "unresolved", not failed.

## Placement rules (added by the lead, 2026-12-08)
1. `layer` = the ONE layer where the product's main job is done; `also_layers` = other layers it really occupies
   (it ships a distinct component there). A product is not on a layer merely because it depends on it.
2. L0 holds surface KINDS (chat window, IDE pane, CLI, voice, messaging bot), not products. Products that own a
   surface are L1 with the surface kind named on the page. L0 therefore has a layer page but no product pages.
3. L2 holds agent-definition FORMATS and conventions (AGENTS.md, Agent Skills, rules files, custom GPT configs),
   not the individual prompts.
4. L4 holds specifications (a wire format or schema that several independent products implement). A single
   vendor's API is L7, unless it has become a de-facto wire protocol others implement (then: a separate L4 page for
   the protocol, e.g. "OpenAI-compatible API", and the L7 page for the vendor's service).
5. L7 = you send tokens in/out over the network or through a proxy, and somebody else chose the server.
   L8 = the process that loads weights and runs the forward pass. A hosted service wrapping an L8 server is L7.
6. L9 holds formats (GGUF, safetensors), techniques-as-artifacts (LoRA adapters, AWQ/GPTQ quantised weights), and
   model FAMILIES (one page per family, not per version). The Hugging Face Hub is L9 distribution.
7. L14 = rented or owned machines (you get a machine or a GPU-second); L6 = you get an agent resource. A
   serverless-GPU product with a sandbox API (Modal) is L14 with also_layers L5.
8. L15 has few "products"; its pages are ISAs and intermediate/machine code levels (x86-64, AArch64, RISC-V, PTX,
   SASS, SPIR-V).
9. Name collisions, always disambiguated in titles and slugs: Triton Inference Server (L8, `triton-inference-server`)
   vs Triton language (L11, `triton-lang`); TensorRT (L10) vs TensorRT-LLM (L8); llama.cpp (L8) vs ggml (L11) vs GGUF
   (L9); Amazon Bedrock (L7) vs Bedrock Agents / AgentCore (L6); Vertex AI (L7) vs Gemini Enterprise Agent Runtime
   (L6); Gemini models (L9) vs Gemini API (L7) vs Gemini app (L1); Claude models (L9) vs Anthropic API (L7) vs
   Claude apps / Claude Code (L1) vs Claude Agent SDK (L3) vs Claude Managed Agents (L6); MLX (L10) vs MLX-LM (L8);
   ONNX format (L9) vs ONNX Runtime (L10); Letta framework (L3) vs Letta Cloud (L6).

## Layer page slugs (fixed; everyone links these)
l0-end-user-surface, l1-application, l2-agent-definition, l3-orchestration-framework, l4-protocols,
l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server, l9-model-artifact,
l10-ml-framework, l11-kernels-libraries, l12-gpu-runtime-compiler, l13-driver-os-container,
l14-compute-infrastructure, l15-isa-machine-code, l16-silicon-hardware

## Change log
- 2026-12-08 (lead): layer list unchanged. Added the placement rules above (why: the draft did not say how to
  place multi-layer products, what L0/L2/L15 pages are, or where the L4/L7, L7/L8 and L6/L14 borders run), fixed
  the layer-page slugs (why: six areas must link to each other without coordination), and listed the name
  collisions (why: "Triton", "Gemini", "Claude", "Bedrock" each name things on 2-5 layers).
- 2026-12-08 (lead, at integration): added role value `format` (why: L2 pages are file conventions, and the area
  lead had to label them `protocol`, which they are not; the 5 L2 pages now use it). Added license value
  `source-available` (why: n8n, Dify and similar licences are neither open-source nor closed; the frameworks area
  already used the word). Added the optional frontmatter key `l6_test: met | boundary | unresolved` on every page
  that was tested against the L6 definition (why: 14 candidates did not pass and sit on L1/L3/L5/L7; the key keeps
  the test result findable). Vendor values of the multi-layer vendors were normalised to one spelling.

## Edges (links between pages)
runs-on (lower layer it executes on), deploys-to, speaks (protocols), uses-model, alternative-to (same layer only),
part-of (vendor/suite).
