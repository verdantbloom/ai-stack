# Researcher brief: area-surface-s4 (personal-agent apps L1, agent-definition formats L2)

You are researcher area-surface-s4 for the AI Stack wiki, area area-surface. Working dir:
<workdir>. Today is 2026-12-08. Write one page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (no Task tool, no background agents, no spawning). One plain command per Bash call (no
`;`, `&&`, pipes). Write only inside wiki/ai-stack/products/ and reports/. Primary sources first (spec sites, GitHub
repos/READMEs/LICENSE files, vendor docs). Every claim gets a source URL + access date 2026-12-08 and an evidence
level: VERIFIED (read in primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc),
UNVERIFIED (source failed). A failed/404 source = UNVERIFIED, never "not supported". Never invent a product,
feature, version or date; write "unknown". Public information only.

## Items (work in this order)
| slug | product | layer | also_layers | pin down | start URLs |
|---|---|---|---|---|---|
| hermes-agent | Hermes Agent (Nous Research; VERIFY) | L1 | [] | confirm from the GitHub repo: what it is (self-hosted personal agent? CLI + messaging gateways?), maintainer, license, model choice, skills/memory, MCP. Not the Hermes model family (L9) | https://github.com/NousResearch/hermes-agent , https://nousresearch.com |
| openclaw | OpenClaw (VERIFY current name/status; previously Clawdbot / Moltbot?) | L1 | [] | confirm name history, maintainer/foundation status, what it is (self-hosted personal assistant gateway with WhatsApp/Telegram/Slack/Discord surfaces?), license, models, skills (ClawHub?), security caveats with source | https://github.com/openclaw/openclaw , https://openclaw.ai |
| agents-md | AGENTS.md | L2 | [] | spec home (agents.md), steward (Agentic AI Foundation / Linux Foundation? verify), what it expresses (plain markdown instructions only), nesting rules, which products read it (Codex, Cursor, Copilot, Gemini CLI via config, opencode, Jules, Aider via config...) each with a source | https://agents.md , https://github.com/agentsmd/agents.md |
| agent-skills | Agent Skills (SKILL.md format) | L2 | [] | spec home (agentskills.io), origin Anthropic (Oct 2025), open standard (Dec 2025), frontmatter fields (name, description, allowed-tools...), progressive disclosure, scripts/resources, which products read it (Claude Code, Claude apps, Claude API/Agent SDK, Codex, Copilot, Cursor, Gemini CLI, opencode...) each with a source | https://agentskills.io , https://github.com/anthropics/skills , https://code.claude.com/docs/en/skills |
| claude-md-and-rules-files | CLAUDE.md and rules files (CLAUDE.md, .cursor/rules *.mdc, .github/copilot-instructions.md and *.instructions.md, .windsurf/rules, .clinerules, GEMINI.md, CONVENTIONS.md for Aider) | L2 | [] | one page; for each file: who reads it, where it lives, scoping (glob/always/manual), import syntax, relation to AGENTS.md | https://code.claude.com/docs/en/memory , https://cursor.com/docs/context/rules , https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot |
| custom-gpts-and-gems | Custom GPTs, Gems and Claude Projects (hosted no-code agent configs) | L2 | [] | for each: where configured, what it can express (instructions, knowledge files, actions/OpenAPI, apps), sharing/store, export? (none portable), status in Dec 2026 | https://help.openai.com/en/articles/8554397-creating-a-gpt , https://support.google.com/gemini (Gems), https://support.claude.com (Projects) |
| claude-code-plugins (opt) | Claude Code plugins and marketplaces | L2 | [] | plugin.json, what a plugin bundles (commands, agents, skills, hooks, MCP servers), marketplaces | https://code.claude.com/docs/en/plugins |
| goose (opt) | goose (Block; maybe moved to Agentic AI Foundation) | L1 | [] | CLI + desktop, any model, MCP-native extensions, recipes, license Apache-2.0 | https://github.com/block/goose |

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity,
vendor).
- L1 apps (hermes-agent, openclaw, goose): role: app; operated_by: self-hosted/local; license as in repo LICENSE;
  vendor kebab-case (nous-research, ...).
- L2 formats: role: protocol (a written convention several products implement); operated_by: local (files in a repo)
  except custom-gpts-and-gems: provider-managed; license: the spec's licence (e.g. "open-source (MIT)" or "open
  specification (licence unknown)") or proprietary; maturity with date + source; vendor: the steward (e.g.
  agentic-ai-foundation, anthropic, openai/google/anthropic for the combined page: write "multiple").
  For L2 pages the Capabilities table is a "what it can express / who reads it" table: rows such as instructions,
  tool permissions, scripts, file location and scoping, and one row per reading product, each with a source.
First paragraph: what it is, who runs/stewards it, what it is NOT (e.g. "AGENTS.md is a file convention, not a
protocol on the wire"). "Where it sits" block; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary
first). Check the CURRENT name, owner and status as of December 2026; say so if renamed, keep the slug. If a product
cannot be confirmed from a primary source, write a short stub that says so.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l0-end-user-surface, l1-application, l2-agent-definition, l3-orchestration-framework, l4-protocols,
l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server, l9-model-artifact.
Product slugs you may link: your own items (opt ones only if you wrote them), and: claude-code, openai-codex,
gemini-cli, cursor, windsurf, github-copilot, cline, aider, opencode, devin, claude-apps, chatgpt, gemini-app,
claude-agent-sdk, openai-agents-sdk, mcp, anthropic-api, openai-api, openrouter, ollama, claude-models, gpt-models.
Everything else is plain text. Alternatives = same-layer only.

Write each page as soon as you have enough for it, then go to the next. Budget is tight (cap $3.5): at most ~6
fetches per item; use WebSearch only when a fetch fails. Finish with reports/area-surface-s4.md (pages written,
sources that failed, gaps). Your final reply: the report text.
