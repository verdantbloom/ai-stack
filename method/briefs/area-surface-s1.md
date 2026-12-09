# Researcher brief: area-surface-s1 (hosted chat apps, L1)

You are researcher area-surface-s1 for the AI Stack wiki, area area-surface. Working dir:
<workdir>. Today is 2026-12-08. Write one product page per item below into
wiki/ai-stack/products/<slug>.md, exactly in the format of context/page-format.md (read it and
context/taxonomy.md first). Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file
instead of duplicating.

Rules: do the work yourself (no Task tool, no background agents, no spawning). One plain command per Bash call (no
`;`, `&&`, pipes). Write only inside wiki/ai-stack/products/ and reports/. Primary sources first (vendor docs, help
centers, release notes). Every claim gets a source URL + access date 2026-12-08 and an evidence level: VERIFIED (read
in primary source), SECONDARY (news/blog), MARKETING (vendor claim with no technical doc), UNVERIFIED (source failed).
A failed/404 source = UNVERIFIED, never "not supported". Never invent a product, feature, version, price or date;
write "unknown". Public information only.

## Items (work in this order)
| slug | product | layer | also_layers | pin down | start URLs |
|---|---|---|---|---|---|
| claude-apps | Claude apps (Claude.ai web, desktop, mobile) | L1 | [] | surfaces (web/desktop/mobile/voice/Chrome ext), Projects, connectors/MCP, Skills support, model choice (Anthropic only), Claude Code inside app? | https://support.claude.com , https://claude.ai/download |
| chatgpt | ChatGPT | L1 | [] | surfaces (web, desktop, mobile, voice, Atlas browser?), agent mode, apps/connectors (Apps SDK / MCP), custom GPTs, model choice (OpenAI only) | https://help.openai.com , https://openai.com/chatgpt |
| gemini-app | Gemini app (gemini.google.com, Android/iOS) | L1 | [] | surfaces, Gems, agent mode, extensions/apps, relation to Google Assistant on Android | https://gemini.google/ , https://support.google.com/gemini |
| microsoft-365-copilot | Microsoft 365 Copilot (and the consumer Microsoft Copilot app, distinguish) | L1 | [] | surfaces (Office apps, Teams, Copilot app, Windows), agents, which models (OpenAI and Anthropic?), Copilot Studio is L6 (link only) | https://learn.microsoft.com/en-us/copilot/microsoft-365/ |
| perplexity | Perplexity (answer engine; Comet browser) | L1 | [] | surfaces, model choice (multiple vendors), Sonar API is L7 (mention only), Comet | https://www.perplexity.ai/help-center , https://docs.perplexity.ai |
| apple-intelligence | Apple Intelligence (Siri, Writing Tools; on-device + Private Cloud Compute; ChatGPT integration) | L1 | [] | surfaces (OS-level assistant), on-device vs PCC vs third-party models, Foundation Models framework for devs (mention) | https://www.apple.com/apple-intelligence/ , https://security.apple.com/blog/private-cloud-compute/ |
| grok (opt) | Grok app (xAI) | L1 | [] | only if budget remains | https://x.ai |
| le-chat (opt) | Le Chat (Mistral AI) | L1 | [] | only if budget remains | https://mistral.ai , https://docs.mistral.ai |

Per page: 350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity,
vendor); role: app; operated_by: provider-managed (or hybrid if part runs on-device, e.g. Apple Intelligence);
license: proprietary; vendor: kebab-case org (anthropic, openai, google, microsoft, perplexity, apple, xai,
mistral-ai). First paragraph: what it is, who runs it, what it is NOT (e.g. "the Claude apps are not the Claude
models (L9) nor the Anthropic API (L7)"). A "Where it sits" block; a Capabilities table of 5-9 rows (capability |
detail | evidence | source URL + access date); "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary
first). Maturity carries a date and source. Name the SURFACE KINDS (web chat, desktop app, mobile app, IDE pane,
terminal CLI, voice, messaging bot, phone, browser extension, OS-level assistant) and the models it can use (fixed
vendor / any API / local), whether an agent loop is built in, extensibility (MCP, skills, plugins). Check the CURRENT
name, owner and status as of December 2026; say so if renamed, keep the slug. If unconfirmable, a short stub saying so.

Links: wikilinks only in the form [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l0-end-user-surface, l1-application, l2-agent-definition, l3-orchestration-framework, l4-protocols,
l5-tools-services, l6-managed-agent-platform, l7-model-api-gateway, l8-inference-server, l9-model-artifact.
Product slugs you may link: your own items above (opt ones only if you wrote them), and: claude-code, openai-codex,
github-copilot, custom-gpts-and-gems, agent-skills, mcp, anthropic-api, openai-api, gemini-api, mistral-api,
claude-models, gpt-models, gemini-models, mistral-models, copilot-studio, gemini-enterprise, azure-ai-foundry-models,
notebooklm is NOT allowed (opt, not yours). Everything else is plain text. Alternatives = same-layer (L1) products only.

Write each page as soon as you have enough for it, then go to the next. Budget is tight (cap $3.5): at most ~6
fetches per product; use WebSearch only when a fetch fails. Finish with reports/area-surface-s1.md (pages written,
sources that failed, gaps). Your final reply: the report text.
