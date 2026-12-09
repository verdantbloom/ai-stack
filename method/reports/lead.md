# Lead report: AI Stack wiki section, 2026-12-08

## Result
All acceptance points are met. wiki/ai-stack/ holds 275 files (about 162,600 words):

| kind | count |
|---|---|
| layer pages | 17 of 17 |
| product pages | 220 (target was about 150) |
| compare pages (same-layer only) | 22 |
| vendor pages | 14 (the 10 required, plus Mistral AI, LangChain, Cloudflare, Intel) |
| hub and method | index.md (with the "fully local stack" walkthrough), about.md |

Checks run at the end (reports/lead-check.py): 0 broken wikilinks, 0 frontmatter problems (8 keys, role and
operated_by values, a layer id on every product page), 0 duplicate titles, no page under 200 words.
Evidence labels on product pages: 1,570 VERIFIED, 224 SECONDARY, 57 MARKETING, 299 UNVERIFIED.

## Product pages per layer (primary layer)
| layer | pages | layer | pages |
|---|---|---|---|
| L0 End-user surface | 0 (kinds only, by rule) | L9 Model artifact | 14 |
| L1 Application | 33 | L10 ML framework | 10 |
| L2 Agent definition | 5 | L11 Kernels / libraries | 8 |
| L3 Orchestration framework | 28 | L12 GPU runtime / compiler | 7 |
| L4 Protocols | 9 | L13 Driver / OS / container | 7 |
| L5 Tools and services | 28 | L14 Compute infrastructure | 7 |
| L6 Managed agent platform | 17 | L15 ISA / machine code | 6 |
| L7 Model API / gateway | 18 | L16 Silicon / hardware | 10 |
| L8 Inference server | 13 | **total** | **220** |

L6: 31 candidates were tested against the three-test definition. 17 passed and are L6. 14 did not pass or are
unresolved; they sit on L1/L3/L5/L7 with `l6_test: boundary` or `unresolved` (table in reports/area-platforms.md).
Three passing products were not in my starting list and were found by the area: OpenAI Agents API (the current
OpenAI hosted-agent product), DigitalOcean Managed Agents, Alibaba Cloud AgentRun.

## Spend per agent (logs/*.json, total_cost_usd)
| agent | model | cost $ | agent | model | cost $ |
|---|---|---|---|---|---|
| area-surface | Opus | 3.43 | area-platforms | Opus | 3.68 |
| area-surface-s1..s4 | Sonnet | 0.52, 0.96, 0.72, 0.54 | area-platforms-s1..s4 | Sonnet | 1.21, 0.85, 0.99, 0.91 |
| area-surface-urls | Haiku | 0.01 | area-platforms-urls | Haiku | 0.01 |
| area-frameworks | Opus | 4.14 | area-models-serving | Opus | 3.22 |
| area-frameworks-s1..s4 | Sonnet | 0.94, 0.96, 1.05, 0.64 | area-models-serving-s1..s5 | Sonnet | 0.83, 0.49, 0.83, 1.04, 0.66 |
| area-frameworks-urls | Haiku | 0.01 | area-models-serving-urls | Haiku | 0.01 |
| area-protocols-tools | Opus | 4.10 | area-compute | Opus | 5.17 |
| area-protocols-tools-s1..s4 | Sonnet | 0.92, 1.25, 0.95, 1.00 | area-compute-s1..s5 | Sonnet | 0.69, 1.09, 0.55, 1.22, 1.64 |
| area-protocols-tools-urls | Haiku | 0.01 | area-compute-urls | Haiku | 0.01 |

Child agents: 38 spawned (6 Opus, 26 Sonnet, 6 Haiku), **$47.25** in total, against summed caps of $149.80.
No agent ended in error or hit its cap. Lead (Fable): about $5.2 of $25 at the time of writing (logs/lead.json is
written only when the lead exits).

## Citation spot-checks by the lead (24 checked, 24 confirmed)
Method: fetch the cited URL with curl and look for the claim's key words in the returned text
(reports/lead-spotcheck.py, lead-spotcheck2.py). Five GitHub API URLs were rate-limited (403) from this host; I
re-checked those claims on the matching github.com HTML pages.

| # | page | claim | source | result |
|---|---|---|---|---|
| 1 | cursor | Cursor is part of SpaceX | cursor.com/blog/joining-spacex | confirmed (page title "Cursor is now a part of SpaceX") |
| 2 | cursor | Renamed Grok Build | grok.com/news/cursor-is-now-grok-build | confirmed (title; the date 2026-11-30 was not checked) |
| 3 | windsurf | Windsurf becomes Devin Desktop on 2026-06-02 | docs.devin.ai/desktop/devin-desktop-faq.md | confirmed |
| 4 | mcp | Revision 2026-07-28 removes sessions and the initialize handshake | modelcontextprotocol.io/specification/2026-07-28/changelog | confirmed |
| 5 | tgi | Repository archived 2026-03-21 | github.com/huggingface/text-generation-inference | confirmed (banner "archived by the maintainer on Mar 21, 2026") |
| 6 | pytorch | Latest release v2.15.0 | github.com/pytorch/pytorch/releases/latest | confirmed (redirects to tag v2.15.0) |
| 7 | onnx-runtime | Latest release v1.32.0 | github.com/microsoft/onnxruntime/releases/latest | confirmed |
| 8 | gemma | Gemma 4 licence is Apache 2.0 | ai.google.dev/gemma/docs/gemma_4_license | confirmed |
| 9 | ptx | Current document is PTX ISA 9.5 | docs.nvidia.com/cuda/parallel-thread-execution/ | confirmed |
| 10 | llama-stack | "Llama Stack is now OGX" | github.com/ogx-ai/ogx | confirmed |
| 11 | llama-stack | ogx 2.0.0 | pypi.org/pypi/ogx/json | confirmed |
| 12 | langfuse | LICENSE: copyright ClickHouse, MIT outside ee/ | raw.githubusercontent.com/langfuse/langfuse/main/LICENSE | confirmed |
| 13 | agents-md | Stewarded by the Agentic AI Foundation | agents.md | confirmed |
| 14 | gemini-enterprise-agent-runtime | Agent Engine renamed Agent Runtime | docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes | confirmed that both names appear; the rename date 2026-04-22 was not checked |
| 15 | autogen | README: archived, start with Microsoft Agent Framework | raw.githubusercontent.com/microsoft/autogen/main/README.md | confirmed |
| 16 | openclaw | Name history Clawdbot, Moltbot, OpenClaw (2026-01-30) | docs.openclaw.ai/start/lore | confirmed |
| 17 | custom-gpts-and-gems | GPTs retire 2026-12-11; FedRAMP/deferral 2027-02-28 | help.openai.com/en/articles/8554397 | confirmed |
| 18 | claude-managed-agents | Beta status | platform.claude.com/docs/en/managed-agents/overview | confirmed ("Beta" label; other rows on the page not checked) |
| 19 | bedrock-agents | "Agents Classic", closed to new customers from 2026-07-30 | docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.md | confirmed |
| 20 | openai-agentkit | Agent Builder shut down 2026-11-30 | developers.openai.com/api/docs/guides/agent-builder.md | confirmed |
| 21 | bedrock-agentcore | Runtime uses microVM session isolation | docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html | confirmed |
| 22 | vllm | Apache-2.0 | raw.githubusercontent.com/vllm-project/vllm/main/LICENSE | confirmed |
| 23 | a2a | 1.0.x released | github.com/a2aproject/A2A/releases/latest | confirmed (v1.0.1) |
| 24 | firecracker | microVMs on KVM | Firecracker README | confirmed |

I chose the most surprising claims on purpose (renames, shutdowns, acquisitions after mid-2026). The URL checkers
separately fetched about 1,130 cited URLs across the six areas: 11 were really dead; all were replaced or their
claims marked UNVERIFIED by the area leads. A 200 answer shows a page exists, not that it supports the claim.

## What the lead changed at integration
- Taxonomy (context/taxonomy.md, change log at the bottom): 9 placement rules, fixed layer-page slugs, a list of
  name collisions; new role value `format` (the 5 L2 pages), new licence value `source-available`, optional key
  `l6_test`.
- Vendor field normalised on the multi-layer vendors (e.g. "nvidia"/"NVIDIA", "aws"/"AWS", "google"/"google-cloud",
  three spellings of Hugging Face, three of LangChain).
- Wikilinks inside tables: six surface-area files used the escaped form `[[slug\|Name]]`, all others the plain
  form of page-format.md. Unified to the plain form (see open question 1).
- "Verdict:" lines glued to the L6 test tables were separated on 31 pages.
- Vendor pages and index.md are generated from page frontmatter by reports/lead-build.py (template:
  reports/lead-index-template.md); re-run it after adding pages.

## The 5 worst confusions fixed
1. **"OpenAI hosted agents" pointed at a dead product.** My brief listed AgentKit / Agent Builder as the L6
   candidate. Agent Builder shut down on 2026-11-30. The area found the current product (OpenAI Agents API, beta),
   gave it its own L6 page, moved AgentKit to L1 as deprecated, and repointed the "Alternatives" on four L6 pages.
   The Responses API stays L7 (boundary), the Assistants API is retired.
2. **One name on up to five layers** (Claude, Gemini, Copilot, Bedrock, Triton, TensorRT, MLX, llama/ggml/GGUF, CUDA,
   three different "ACP"s). Each page's first paragraph says what it is and is not; the hub has a "Names that mean
   several things" table with one link per layer.
3. **Framework vs the same company's cloud vs the platform it deploys to** (LangGraph / LangSmith / LangSmith
   Deployment; CrewAI / AMP; Letta / Letta Cloud; ADK / Agent Runtime; Claude Agent SDK / Managed Agents). Split
   into separate L3, L5 and L6 pages; Managed Agents is documented as its own harness, not a host for SDK code.
4. **Cross-layer "alternatives" and "runs on".** Memory stores listed an L3 framework and vector DBs as
   alternatives; wrappers (NIM, Dynamo, KServe, Ray Serve, OpenRouter) "ran on" same-layer engines; model families
   "ran on" servers. Relabelled to "wraps / orchestrates / routes to / loaded by", and alternatives cut to the same
   layer or sub-kind.
5. **Stale names and statuses taken from memory or search snippets.** Cursor (now Grok Build), Windsurf (now Devin
   Desktop), Llama Stack (now OGX), Vertex AI and Azure AI Foundry renames, TGI archived, AutoGen archived, Bedrock
   Agents closed to new customers; in the compute area seven framework versions were out of date and were corrected
   from release pages. Slugs keep the old names; titles show the current ones; the hub lists the changes.

Also fixed: free-text `operated_by` and invented role values on the platform pages; `also_layers: [L6]` on
products that had not passed the test; "open-source" on fair-code licences (n8n, Dify) and on Arize Phoenix
(Elastic License 2.0).

## What is weak
- **Lower layers rest on secondary sources.** Intel, Arm, Khronos, UXL and JEDEC sites block scripted fetches, so
  x86-64, arm64, risc-v, vulkan, opencl, sycl-oneapi, webgpu, hbm and core-ml carry many SECONDARY/UNVERIFIED rows.
  Two compute researchers (s1, s3) could not fetch pages at all and worked from search snippets; the area lead
  re-verified versions and licences, not every row.
- **Model-family pages** (gpt-models, gemini-models, claude-models, qwen, deepseek-models) name 2026 generations
  from one vendor page each; model ids and context windows are partly unknown.
- **L6 gaps:** pricing not read for five platforms; maximum session length unknown for four; A2A support unknown
  for most; servicenow-ai-agents is a stub; alibaba-cloud-agentrun rests on search excerpts; copilot-studio's T2
  is unresolved and decides whether it is L6.
- **Thin pages:** grok, genkit, flowise, lancedb, sglang, azure-vms, dspy, haystack.
- **Coverage holes:** no consumer-GPU page on L16, no AMD GPU ISA page on L15, no Slurm / Kata / GPU Operator on
  L13, only 7 providers on L14; Antigravity CLI, Mistral Vibe, AP2 and several Cline forks have no page.
- **VERIFIED means an agent read it today.** My 24 spot-checks all held, but that is 24 out of about 1,570.
- Scratch files from researchers remain in reports/ (`_s3_*`, `_fw_*`, helper scripts); harmless, not deleted.

## Open questions for the maintainer
1. Which renderer does wiki.verdantbloom.bar use? Wikilinks inside tables are written `[[path|Name]]` everywhere
   now. If the renderer needs `[[path\|Name]]` inside tables (Obsidian-style), one search-and-replace fixes it.
2. Slugs keep the old names (cursor, windsurf, le-chat, llama-stack, vertex-ai, azure-ai-foundry-*) while titles
   show the new ones. Keep it that way, or rename the files and add redirects?
3. I wrote 220 product pages against a target of about 150, at $47 of the $150 child budget. Should a second
   round fill the holes listed above (about 25 pages) and re-verify the weak lower-layer pages with a real
   browser?
4. L6 strictness: copilot-studio, relevance-ai, servicenow-ai-agents and trigger-dev are "unresolved". Leave them
   on their current layers until primary docs settle it, or list them on the L6 page as provisional members?
5. The model-family pages will age fastest. Do you want them dated more visibly, or refreshed on a schedule?
6. Vendor pages exist for 14 vendors. Others span layers too (Cognition, IBM, Alibaba, ClickHouse, the Linux
   Foundation / Agentic AI Foundation as a steward). Add them?
