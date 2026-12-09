# Researcher brief: area-surface-s3 (AI IDEs and self-hosted/local chat apps, L1)

You are researcher area-surface-s3 for the AI Stack wiki, area area-surface. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (no Task tool, no background agents, no spawning). One plain command per Bash call (no
`;`, `&&`, pipes). Write only inside wiki/ai-stack/products/ and reports/. Primary sources first (official docs,
GitHub repos/READMEs/LICENSE files, changelogs). Every claim gets a source URL + access date 2026-12-08 and an
evidence level: VERIFIED (read in primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical
doc), UNVERIFIED (source failed). A failed/404 source = UNVERIFIED, never "not supported". Never invent a product,
feature, version or date; write "unknown". Public information only.

## Items (work in this order)
| slug | product | layer | also_layers | pin down | start URLs |
|---|---|---|---|---|---|
| cursor | Cursor (Anysphere) | L1 | [] | VS Code fork, agent mode, own models (Composer?) + third-party, BYO API key limits, MCP, .cursor/rules, background agents (L6 opt page, do not link), CLI | https://cursor.com/docs |
| windsurf | Windsurf (now owned by Cognition, verify) | L1 | [] | ownership history 2025 (OpenAI deal fell through, Google licensing, Cognition acquisition), Cascade agent, models, MCP, rules | https://docs.windsurf.com |
| github-copilot | GitHub Copilot | L1 | [] | surfaces (VS Code, JetBrains, Visual Studio, github.com, CLI, mobile), model picker (OpenAI, Anthropic, Google), agent mode, coding agent (cloud, separate L6 opt page: plain text), MCP, copilot-instructions.md, AGENTS.md | https://docs.github.com/en/copilot |
| open-webui | Open WebUI | L1 | [] | self-hosted web UI; needs Ollama or OpenAI-compatible endpoint (does NOT embed an engine? verify), license change (BSD-3 + branding clause, "Open WebUI License"), pipelines, tools, MCP | https://docs.openwebui.com , https://github.com/open-webui/open-webui |
| librechat | LibreChat | L1 | [] | self-hosted, multi-provider, agents, MCP, license MIT, ownership (acquired by ClickHouse 2025? verify) | https://www.librechat.ai/docs , https://github.com/danny-avila/LibreChat |
| lm-studio | LM Studio | L1 | [L8] | desktop app embedding llama.cpp and MLX engines (L8 component), local server OpenAI-compatible, MCP host, license (app proprietary, free for work?; lms CLI / SDK MIT) | https://lmstudio.ai/docs |
| jan | Jan (Menlo Research / janhq) | L1 | [L8] | desktop app, embedded llama.cpp engine, local API server, remote providers, MCP, license (Apache-2.0? verify) | https://jan.ai/docs , https://github.com/janhq/jan |
| anythingllm | AnythingLLM (Mintplex Labs) | L1 | [] | desktop + docker, RAG workspaces, agents, embeds a local LLM provider? (verify; may bundle Ollama-like engine), MCP, license MIT | https://docs.anythingllm.com , https://github.com/Mintplex-Labs/anything-llm |

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity,
vendor); role: app; operated_by: local / self-hosted / provider-managed / hybrid; license: "open-source (MIT)" etc. or
proprietary (say "open-source (custom: Open WebUI License, BSD-3 based with branding clause)" style if mixed); vendor:
kebab-case org. First paragraph: what it is, who runs it, what it is NOT (e.g. "Open WebUI is not an inference
server; it needs one"). "Where it sits" block; Capabilities table of 5-9 rows (capability | detail | evidence |
source URL + access date); "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity
carries a date and source. For each: surface kinds (IDE, desktop app, web chat, ...), model choice (fixed vendor /
any API / local), whether it embeds an inference engine (then also_layers [L8]) or needs one, agent loop built in,
MCP/rules/extensibility, license. Check the CURRENT name, owner and status as of December 2026; say so if
renamed/acquired, keep the slug.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l0-end-user-surface, l1-application, l2-agent-definition, l3-orchestration-framework, l4-protocols,
l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server, l9-model-artifact.
Product slugs you may link: your own items above, and: claude-code, openai-codex, cline, devin, claude-apps, chatgpt,
agents-md, claude-md-and-rules-files, mcp, openai-compatible-api, agent-client-protocol, anthropic-api, openai-api,
gemini-api, openrouter, litellm, ollama, llama-cpp, vllm, mlx-lm, localai, gguf, claude-models, gpt-models,
gemini-models, qdrant, chroma, pgvector, lancedb. Everything else is plain text. Alternatives = same-layer (L1) only.

Write each page as soon as you have enough for it, then go to the next. Budget is tight (cap $3.5): at most ~6
fetches per product; use WebSearch only when a fetch fails. Finish with reports/area-surface-s3.md (pages written,
sources that failed, gaps). Your final reply: the report text.
