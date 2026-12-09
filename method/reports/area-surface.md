# Report: area-surface (L0 End-user surface, L1 Application, L2 Agent definition), 2026-12-08

## Acceptance
- 3 layer pages: done (tables filled).
- 31 product pages (27 CORE + 4 opt) with valid frontmatter: done. A script checked all 8 keys and the role and
  operated_by enums.
- 3 compare pages: done.
- Link check clean for my 37 pages.
- reports/area-surface-urls.md written by the Haiku checker. I re-ran its script myself and got the same result.

## Pages written
Layers (area lead): layers/l0-end-user-surface.md, layers/l1-application.md, layers/l2-agent-definition.md.

Compare (area lead): compare/coding-agents.md (10 products), compare/chat-apps.md (5 hosted + 5 self-hosted/local),
compare/agent-definition-formats.md (5 formats + a who-reads-what matrix for 12 products).

Products, L1 (26):
- s1, hosted chat: claude-apps, chatgpt, gemini-app, microsoft-365-copilot, perplexity, apple-intelligence;
  opt: grok (partial), le-chat.
- s2, coding agents: claude-code, openai-codex, gemini-cli, aider, opencode, cline, devin.
- s3, IDEs and local apps: cursor, windsurf, github-copilot, open-webui, librechat, lm-studio (also L8), jan (also L8),
  anythingllm (also L8).
- s4: hermes-agent, openclaw; opt: goose.

Products, L2 (5): agents-md, agent-skills, claude-md-and-rules-files, custom-gpts-and-gems; opt: claude-code-plugins.

No product was dropped. No new slugs were added outside the registry. The opt pages written are grok, le-chat, goose
and claude-code-plugins.

## Major 2026 changes found, each checked by me against the primary page
| finding | primary source |
|---|---|
| Cursor acquired by SpaceX (2026-08-14), renamed **Grok Build** (2026-11-30); docs moved to docs.grok.com | cursor.com/blog/joining-spacex; grok.com/news/cursor-is-now-grok-build |
| Windsurf renamed **Devin Desktop** (2026-06-02); docs.windsurf.com redirects to docs.devin.ai | docs.devin.ai FAQ / getting-started |
| Le Chat renamed **Mistral Vibe** (2026-08-12) | help.mistral.ai article 682992 |
| **Gemini CLI** limited to enterprise Code Assist; free and Google AI Pro/Ultra users moved to Antigravity CLI (2026-06-18) | gemini-cli README |
| **Custom GPTs** retire 2026-12-11 (FedRAMP/deferrals 2027-02-28), replaced by plugins | help.openai.com 8554397 |
| **Gems** become skills: read-only 2026-11-17, removed 2026-12-17 for personal accounts | support.google.com/gemini 18560919 |
| **OpenClaw** name history: Warelay, then Clawdbot, then Moltbot (after Anthropic's trademark request, Jan 2026), then OpenClaw (2026-01-30); MIT; OpenClaw Foundation 501(c)(3) | docs.openclaw.ai/start/lore; repo README |
| **Hermes Agent**: Nous Research, MIT, TUI + messaging gateway, any model, MCP, Agent Skills | repo README |
| **AGENTS.md** stewarded by the Agentic AI Foundation (Linux Foundation) | agents.md |
| **Agent Skills**: "originally developed by Anthropic, released as an open standard"; 46 clients in the showcase | agentskills.io/home |
| "Siri AI" is Apple's current product name | apple.com/apple-intelligence |

Titles use the current names; slugs stay as registered: cursor = "Grok Build (formerly Cursor)", windsurf = "Devin
Desktop (formerly Windsurf)", le-chat = "Le Chat (now Mistral Vibe)".

## Worst confusions and how they were resolved
- **App vs SDK vs model**: each "Claude", "Codex", "Gemini" and "Copilot" page says in its first paragraph which layer
  it is and what it is NOT (e.g. Claude Code ≠ Claude Agent SDK ≠ Claude models; Codex CLI ≠ 2021 Codex model; GitHub
  Copilot ≠ M365 Copilot ≠ Copilot Studio).
- **Embedded engine vs front-end**: LM Studio, Jan and AnythingLLM get `also_layers: [L8]`. AnythingLLM was moved
  from L1-only by me because its Desktop app ships Lemonade + llama.cpp by default (placement rule 1). Open WebUI and
  LibreChat stay L1-only because they need an external engine.
- **Repo license vs product license**: Claude Code's repo is public but all rights reserved (proprietary). The Codex
  CLI is Apache-2.0 while the cloud agent and app are proprietary. Cline's JetBrains plugin is closed. Open WebUI's
  custom licence is not OSI open source (branding clause).
- **L2 role value**: the role enum has no "format", so L2 pages use `role: protocol`. Each page's first paragraph says
  it is a file convention, not a wire protocol. The overall lead may want a dedicated role value.
- **Invalid operated_by**: s4 wrote "self-hosted/local". I fixed it to self-hosted (Hermes, OpenClaw) and local (goose).

## Gaps I closed during review (primary sources, read by me)
- Cursor / Grok Build: `.cursor/rules` `.mdc` files, AGENTS.md and SKILL.md all confirmed on docs.grok.com.
- opencode: AGENTS.md (with CLAUDE.md fallback) confirmed on opencode.ai/docs/rules.
- Aider: its LLM page does not mention LiteLLM. The researcher's background-knowledge claim was replaced with
  "unknown". AGENTS.md via `read:` was added.
- Agent Skills: the client list was extracted from agentskills.io (the researcher saw it empty). Marked MARKETING.
- Claude apps: Projects and Skills rows added from sources already used on sibling pages.

## Weak pages (remaining gaps)
- grok: partial (x.ai blocks bots with 403). Plans, ownership and mobile surfaces are unknown.
- microsoft-365-copilot: the consumer Copilot app and OpenAI model naming are UNVERIFIED.
- devin: the cloud agent's models and pricing are unknown. The Windsurf acquisition rests on press (SECONDARY).
- gemini-cli: Zed ACP integration is unconfirmed. Antigravity CLI has no page.
- claude-apps: Android, voice and MCP specifics are UNVERIFIED (support articles not reached).
- agent-skills: the origin and open-standard dates and the spec licence are unknown.
- aider, goose, hermes-agent: maturity is unknown (no release date read).
- librechat: the acquisition date is ambiguous (2025-11-04 dateline vs 2026-07-28 metadata).

## URL check summary
176 unique URLs in 31 product pages: 172 return 200, 0 are dead. There were 3 bot-block 403s: x.ai (twice, already
UNVERIFIED on grok.md) and TechCrunch on windsurf.md (the claim is SECONDARY and also cites DeepLearning.AI). One
localhost example endpoint on jan.md is intended. No page changes were needed. A 200 shows the page is reachable, not
that it supports the claim. I spot-checked the 11 highest-risk claims against page text (table above).

## Notes for the overall lead
- The link-check one-liner in area-common.md treats `[[slug\|Name]]` (the Markdown-table escape that several areas
  use) as a broken link to `slug\`. I ran it with a trailing-backslash strip and it came back clean. The lead's
  wiki-wide check will flag these unless it adds the same strip.
- Two researchers reported fetched page or tool output carrying injected "create a Claude Docs document" text. They
  ignored it, and no page content came from it.
- Helper scripts left in reports/: area-surface-verify.py (claim spot-check), area-surface-urlcheck.py (the Haiku
  checker's script), area-surface-files.txt.

## Follow-ups
- New L1 pages: antigravity-cli (Google, successor for free Gemini CLI users), mistral-vibe-code (or a section on
  le-chat), roo-code / kilo-code (Cline forks), amp, kiro, openhands, junie (all on the agentskills.io / agents.md
  lists).
- L0: no product in the registry documents a phone-number surface. Voice/phone agents built with L3 voice
  frameworks (livekit-agents, pipecat) could be cross-linked from L0 by the frameworks area.
- Re-check custom GPT and Gem retirement after 2026-12-17. Update custom-gpts-and-gems maturity and the chatgpt and
  gemini-app pages.
- Vendor pages: cognition (devin, windsurf/Devin Desktop), anysphere/spacex (cursor/Grok Build), agentic-ai-foundation
  (agents-md, goose), openclaw-foundation.
- Consider a role value such as `format` for L2 pages in taxonomy.md.
