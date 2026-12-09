# Area-lead brief: area-surface (L0 End-user surface, L1 Application / product, L2 Agent definition)

You are an Opus AREA LEAD named `area-surface`. You MAY spawn agents (via spawn.sh only): exactly 4 Sonnet
researchers (cap 3.5 each) and 1 Haiku URL checker (cap 0.8). FIRST read briefs/area-common.md: it is the rest
of this brief (workflow, spawn/wait usage, researcher template, slug registry, link check).

## Your pages
- Layer pages (you write them): layers/l0-end-user-surface.md, layers/l1-application.md,
  layers/l2-agent-definition.md.
  - L0 has NO product pages: it is a page of surface kinds (web chat, desktop app, mobile app, IDE pane/plugin,
    terminal CLI, voice, messaging/Discord/Slack bots, phone, browser extension, OS-level assistant) with, for each
    kind, the L1 products that own such a surface (linked).
  - L1 comparison table columns: product, vendor, surface kinds, operated_by, models it can use (fixed vendor /
    any API / local), agent loop built in? (yes/no), extensibility (MCP, skills, plugins), license.
  - L2: formats and conventions that define an agent without code: who reads the file, where it lives, what it
    can express (instructions, tools, permissions, scripts), which products honour it.
- Product pages: the area-surface lists in the registry (CORE 27; aim 27-31 pages in total with the opt ones
  ordered by importance).
- Compare pages (you write them): compare/coding-agents.md (Claude Code, OpenAI Codex, Gemini CLI, Cursor,
  Windsurf, GitHub Copilot, Cline, Aider, opencode, Devin: surface, where the loop runs local/cloud, model choice,
  MCP/skills support, license), compare/chat-apps.md (hosted: Claude apps, ChatGPT, Gemini app, M365 Copilot,
  Perplexity; self-hosted/local: Open WebUI, LibreChat, LM Studio, Jan, AnythingLLM),
  compare/agent-definition-formats.md (AGENTS.md vs SKILL.md vs rules files vs custom GPT/Gem configs).

## Suggested slices (4 researchers)
1. Hosted chat apps: claude-apps, chatgpt, gemini-app, microsoft-365-copilot, perplexity, apple-intelligence
   (+ opt grok, le-chat)
2. Coding agents A (terminal/agentic): claude-code, openai-codex, gemini-cli, aider, opencode, cline, devin
3. IDEs and self-hosted/local apps: cursor, windsurf, github-copilot, open-webui, librechat, lm-studio, jan,
   anythingllm
4. Personal-agent apps and L2 formats: hermes-agent, openclaw, agents-md, agent-skills,
   claude-md-and-rules-files, custom-gpts-and-gems (+ opt claude-code-plugins, goose)

## Things to pin down (typical confusions in this area)
- App vs SDK vs model: Claude Code (L1 app) vs Claude Agent SDK (L3, other area) vs Claude models (L9). Codex the
  CLI/app vs the GPT models it runs. GitHub Copilot the product vs the models behind it.
- Which apps let the user bring any model/API (L7) or a local server (L8), and which are tied to one vendor.
- For local apps: do they embed an inference engine (LM Studio, Jan: also_layers L8) or need one (Open WebUI needs
  Ollama or an OpenAI-compatible endpoint)?
- hermes-agent and openclaw: confirm from the GitHub repo / official site what they are, who maintains them and
  their current names; if not confirmable, a stub that says so.
- For L2 formats: the spec's home (agents.md site, agentskills.io / Anthropic docs), and which L1/L3 products read
  each format, with a source per product.

## Acceptance
3 layer pages, >=27 product pages with full frontmatter, 3 compare pages, link check clean for your pages,
reports/area-surface.md written (and reports/area-surface-urls.md by the Haiku agent).
