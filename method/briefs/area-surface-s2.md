# Researcher brief: area-surface-s2 (coding agents, terminal/agentic, L1)

You are researcher area-surface-s2 for the AI Stack wiki, area area-surface. Working dir:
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
| claude-code | Claude Code (Anthropic) | L1 | [] | surfaces (terminal CLI, VS Code/JetBrains, desktop, web/cloud, Slack), loop runs local vs cloud (Claude Code on the web), model choice (Claude via Anthropic API/Bedrock/Vertex/Foundry), MCP, skills, plugins, hooks, subagents, CLAUDE.md, license (proprietary; repo is public but not OSS?). It is NOT the Claude Agent SDK (L3) nor Claude models (L9) | https://code.claude.com/docs , https://github.com/anthropics/claude-code |
| openai-codex | OpenAI Codex (CLI, IDE extension, cloud agent, app) | L1 | [] | Codex CLI license (Apache-2.0? check repo), cloud vs local, models (GPT-5-codex family; can it use other providers/local via config?), AGENTS.md, MCP, skills. Distinguish from the 2021 Codex model | https://developers.openai.com/codex , https://github.com/openai/codex |
| gemini-cli | Gemini CLI (Google) | L1 | [] | license, models (Gemini only?), MCP, extensions, GEMINI.md, free tier, ACP support in Zed | https://github.com/google-gemini/gemini-cli , https://geminicli.com/docs |
| aider | Aider | L1 | [] | license, any-model via LiteLLM, local models, git integration, conventions file, no MCP? (verify) | https://aider.chat/docs/ , https://github.com/Aider-AI/aider |
| opencode | opencode (sst / anomalyco) | L1 | [] | current owner/repo (sst/opencode moved?), license, providers (any via models.dev / AI SDK), TUI + desktop, MCP, AGENTS.md, ACP | https://opencode.ai/docs , https://github.com/sst/opencode |
| cline | Cline | L1 | [] | VS Code extension + CLI, license (Apache-2.0), BYO model any API/local, MCP marketplace, .clinerules, forks (Roo Code, Kilo Code: mention plain text) | https://docs.cline.bot , https://github.com/cline/cline |
| devin | Devin (Cognition) | L1 | [] | cloud agent, surfaces (web, Slack, Linear, API), models unknown/fixed, Windsurf acquisition by Cognition (2025) mention, pricing only with source | https://docs.devin.ai , https://cognition.ai |

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity,
vendor); role: app; operated_by: local (runs on user machine, calls a remote model) / provider-managed / hybrid (both
local CLI and a cloud agent); license: "open-source (Apache-2.0)" etc. or proprietary; vendor: kebab-case org
(anthropic, openai, google, aider-ai, sst or anomaly, cline, cognition). First paragraph: what it is, who runs it,
what it is NOT. "Where it sits" block; Capabilities table of 5-9 rows (capability | detail | evidence | source URL +
access date); "Limits and gotchas"; "Run it locally?" (can it run fully offline with a local model?); "Sources" (3-6
URLs, primary first). Maturity carries a date and source. For each: surface kinds, where the agent loop runs
(local/cloud), model choice (fixed vendor / any API / local), MCP/skills/AGENTS.md support, license. Check the
CURRENT name, owner and status as of December 2026; say so if renamed, keep the slug.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l0-end-user-surface, l1-application, l2-agent-definition, l3-orchestration-framework, l4-protocols,
l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server, l9-model-artifact.
Product slugs you may link: your own items above, and: cursor, windsurf, github-copilot, claude-apps, chatgpt,
agents-md, agent-skills, claude-md-and-rules-files, claude-agent-sdk, openai-agents-sdk, mcp, agent-client-protocol,
anthropic-api, openai-api, gemini-api, amazon-bedrock, vertex-ai, openrouter, litellm, ollama, llama-cpp, vllm,
claude-models, gpt-models, gemini-models. Everything else is plain text. Alternatives = same-layer (L1) only.

Write each page as soon as you have enough for it, then go to the next. Budget is tight (cap $3.5): at most ~6
fetches per product; use WebSearch only when a fetch fails. Finish with reports/area-surface-s2.md (pages written,
sources that failed, gaps). Your final reply: the report text.
