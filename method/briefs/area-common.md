# Common part of every area-lead brief (read fully; it is part of your brief)

Six Opus area leads run in parallel, one per group of layers. Nobody sees anyone else's context. The only things
you share are the files on disk and the SLUG REGISTRY below. Respect it and the wiki links together by itself.

## What an area lead does (in this order)
1. Read context/taxonomy.md (placement rules + fixed layer-page slugs) and context/page-format.md.
2. Within your first 10 turns WRITE your layer pages (wiki/ai-stack/layers/<fixed slug>.md) as a first version from
   what you know: definition, what belongs / does not, boundary tests, sub-kinds, an empty comparison table with
   its columns, depends-on-below / serves-above. You fill the tables in at the end.
3. Split your product list into slices (the number of slices is fixed in your brief) of 6-8 products each, grouped
   so one researcher stays in one sub-topic. Write one brief per slice to briefs/<your-name>-s<N>.md (you are
   allowed to write there) and spawn one Sonnet researcher per slice:
   `<workdir>/spawn.sh sonnet <your-name>-s<N> briefs/<your-name>-s<N>.md 3.5`
   Spawn all slices right away, one Bash call each. Spawn is refused if a name is reused or a limit is hit; do
   not retry with other names or higher caps. You may spawn exactly the number of Sonnet agents your brief states
   (the global cap is shared; one extra spawn by you makes another area's spawn fail).
4. While they run: write your compare pages (wiki/ai-stack/compare/<topic>.md, same-layer comparisons only) and
   write yourself any product page of your core list that you left out of the slices. Do your own research with
   WebFetch/WebSearch, primary sources first.
5. Wait: `<workdir>/wait.sh <name1> <name2> ...` with the Bash timeout set to 600000. It
   waits up to 9 minutes and prints DONE or "still running"; call it again until all are DONE. One plain command
   per Bash call (no `;`, `&&`, pipes).
6. Review: Read every product page of your area. Fix: wrong layer, missing frontmatter keys, claims without a
   source, vendor-vs-product confusion, comparisons across layers, links to slugs that do not exist (run the link
   check below). Fill the comparison tables in your layer pages (one row per product, linked).
7. Spawn ONE Haiku URL checker (after the pages exist):
   `<workdir>/spawn.sh haiku <your-name>-urls briefs/<your-name>-urls.md 0.8`
   Its brief (you write it, self-contained): list of your product page files; for each cited URL run
   `curl -s -o /dev/null -w "%{http_code}" -L --max-time 15 -A "Mozilla/5.0" <url>` (one URL per Bash call, or a
   python3 script using urllib over all files); write the non-200 list (file, URL, code) to
   reports/<your-name>-urls.md. It must not edit wiki pages. Wait for it, then mark each dead URL's claims
   UNVERIFIED on the page or replace the URL with a working primary one. A 403 from a bot-blocking site is
   "unchecked", not dead.
8. Write reports/<your-name>.md: pages written (by layer), products dropped or added and why, the worst
   confusions found and how you resolved them, weak pages, URL-check summary, follow-ups. Your final reply is
   the report text.

Budget: your cap is $9. Researchers do the bulk of the reading; you write structure, review and compare pages.
Do not re-research what a researcher already sourced. If you reach about $7, stop reviewing and write the report.

## Researcher brief template (put this, adapted, into each slice brief; briefs must be self-contained)
```
You are researcher <name> for the AI Stack wiki, area <area>. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.
Items: <slug | product name | layer | also_layers | what to pin down | 1-2 starting URLs>
Per page: 350-700 words; the frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license,
maturity, vendor); a "Where it sits" block; a Capabilities table of 5-9 rows, each with evidence level and a
source URL + access date 2026-12-08; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary
first). Maturity carries a date and source. Check the product's CURRENT name, owner and status as of December
2026 (renames, acquisitions, deprecations are common; say so on the page, keep the slug). If a product no longer
exists or you cannot confirm it from a primary source, write a short stub that says so; never invent.
Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Link only to slugs from the registry list below (given to you) or pages you wrote; everything else is plain text.
Write each page as soon as you have enough for it, then go to the next; do not hold pages back to the end.
Work order = list order. Budget is tight (cap $3.5): at most ~6 fetches per product. Finish with
reports/<name>.md (pages written, sources that failed, gaps).
```
Give each researcher the layer-page slugs and the registry slugs it is likely to link (its own slice + the
obvious neighbours), not the whole registry.

## Page quality bar
- Plain language. First paragraph says what the thing is, who runs it (operated_by), and what it is NOT.
- Layer placement follows the placement rules in context/taxonomy.md. If a product spans layers, say which
  component sits on which layer.
- "Alternatives" lists same-layer products only.
- Version numbers, prices, limits, dates only with a source. Otherwise "unknown".
- No marketing adjectives. MARKETING evidence level for unsupported vendor claims.

## Link check (run before your report; fix or un-link what it prints)
`python3 -c "import re,os,glob;r='wiki/ai-stack';[print(f,l) for f in glob.glob(r+'/**/*.md',recursive=True) for l in re.findall(r'\[\[([^\]|#]+)',open(f).read()) if not os.path.exists('wiki/'+l.strip()+'.md')]"`
It prints every wikilink whose target file is missing, wiki-wide. Fix the ones in YOUR pages: links to a core
slug of another area may be missing only because that area is still writing; leave those. Un-link anything else.

## SLUG REGISTRY (products/<slug>.md). Owner area writes the page; everyone else only links to it.
CORE = will exist; you may link to it. (opt) = written only if budget allows; link to it only if you own it and
wrote it. If you add a product not listed here, pick a new kebab-case slug, check no file has it, and list it in
your report. If a product was renamed, the title uses the current name and the slug stays as below.

### area-surface (L0-L2)
CORE L1: claude-apps (Claude.ai web/desktop/mobile), chatgpt, gemini-app, microsoft-365-copilot, perplexity,
cursor, windsurf, github-copilot, claude-code, openai-codex (CLI/IDE/cloud coding agent), gemini-cli, cline,
aider, opencode, open-webui, librechat, lm-studio (L1, also L8), jan, anythingllm, hermes-agent (Nous Research;
verify), openclaw (verify current name/status), devin, apple-intelligence
CORE L2: agents-md, agent-skills (SKILL.md format), claude-md-and-rules-files (CLAUDE.md, Cursor rules,
copilot-instructions and similar), custom-gpts-and-gems (custom GPTs, Gems, Claude Projects)
(opt): grok, le-chat, meta-ai-app, notebooklm, continue, zed, goose, replit-agent, claude-code-plugins

### area-frameworks (L3)
CORE: openai-agents-sdk, claude-agent-sdk, google-adk, langgraph, langchain, llamaindex, crewai, autogen,
microsoft-agent-framework, semantic-kernel, pydantic-ai, mastra, vercel-ai-sdk, strands-agents, smolagents,
haystack, dspy, agno, letta (framework/server; the cloud is letta-cloud in area-platforms), llama-stack,
livekit-agents, pipecat, n8n, dify, langflow
(opt): spring-ai, genkit, flowise, camel-ai, beeai-framework, koog

### area-protocols-tools (L4-L5)
CORE L4: mcp, a2a, ag-ui, openapi, function-calling (tool-calling JSON-Schema conventions),
openai-compatible-api (Chat Completions / Responses wire format as de-facto protocol), agent-client-protocol
(Zed's ACP, editor<->agent), otel-genai (OpenTelemetry GenAI semantic conventions)
CORE L5: e2b, daytona, browserbase, playwright-mcp, browser-use, firecrawl, tavily, exa, brave-search-api,
pinecone, weaviate, qdrant, chroma, milvus, pgvector, lancedb, mem0, zep, langsmith, langfuse, arize-phoenix,
braintrust, composio
(opt): agentic-commerce-protocol, ap2, llms-txt, stagehand, weave, promptfoo, nemo-guardrails, unstructured

### area-platforms (L6 and its boundary cases)
CORE: claude-managed-agents, bedrock-agentcore, bedrock-agents, gemini-enterprise-agent-runtime (ex Vertex AI
Agent Engine; verify the current name), gemini-enterprise (ex Agentspace), azure-ai-foundry-agent-service,
openai-agentkit (Agent Builder/ChatKit), openai-responses-api (hosted tools; boundary L7/L6),
openai-assistants-api (deprecated), langgraph-platform (LangSmith Deployment), cloudflare-agents, agentforce,
copilot-studio, watsonx-orchestrate, databricks-agent-bricks, snowflake-cortex-agents, letta-cloud, crewai-amp,
mistral-agents-api, temporal (durable execution; boundary case)
(opt): servicenow-ai-agents, oci-generative-ai-agents, relevance-ai, inngest, trigger-dev, restate,
github-copilot-coding-agent, google-jules, cursor-background-agents

### area-models-serving (L7-L9)
CORE L7: anthropic-api, openai-api, gemini-api, vertex-ai, amazon-bedrock, azure-ai-foundry-models (incl. Azure
OpenAI), mistral-api, openrouter, litellm, portkey, cloudflare-ai-gateway, together-ai, fireworks-ai, groqcloud,
cerebras-inference, hf-inference-providers
CORE L8: vllm, sglang, tgi, llama-cpp, ollama, tensorrt-llm, triton-inference-server, nvidia-nim,
nvidia-dynamo, mlx-lm, localai, kserve, ray-serve
CORE L9: gguf, safetensors, onnx (the format), quantization-formats (AWQ, GPTQ, EXL2, bitsandbytes in one page),
lora-adapters (LoRA/PEFT), hugging-face-hub, claude-models, gpt-models, gemini-models, gemma, llama-models,
mistral-models, qwen, deepseek-models
(opt): xai-api, vercel-ai-gateway, replicate, deepinfra, baseten, bentoml, tei, mlc-llm, exo, koboldcpp,
tabbyapi, lemonade, tokenizers, phi, granite

### area-compute (L10-L16)
CORE L10: pytorch, jax, tensorflow, onnx-runtime, mlx, tensorrt, xla, openvino, executorch, core-ml
CORE L11: cublas, cudnn, flashattention, triton-lang, cutlass, ggml, onednn, nccl
CORE L12: cuda, rocm, metal, vulkan, sycl-oneapi, opencl, webgpu
CORE L13: nvidia-gpu-driver, nvidia-container-toolkit, linux-kernel, docker, kubernetes, firecracker, gvisor
CORE L14: aws-ec2, google-compute-engine, azure-vms, coreweave, lambda-cloud, runpod, modal (L14, also L5)
CORE L15: x86-64, arm64, risc-v, ptx (NVIDIA PTX and the NVCC/NVVM path), sass (NVIDIA machine code), spir-v
CORE L16: nvidia-h100, nvidia-blackwell (B200/GB200), amd-instinct (MI300/MI350 series), google-tpu,
aws-trainium, apple-silicon (M-series), hbm, intel-gaudi
(opt): litert, tinygrad, apache-tvm, miopen, apple-accelerate, openblas, directml, zluda, kata-containers,
nvidia-gpu-operator, slurm, wsl2, vast-ai, crusoe, nebius, oci-compute, dgx-spark, nvidia-rubin, microsoft-maia,
meta-mtia, cerebras-wse, groq-lpu, tsmc-cowos, nvidia-rtx-50, amd-ryzen-ai-max, qualcomm-snapdragon-x

### Vendor pages (written by the overall lead, later): link as plain text, not wikilinks.
