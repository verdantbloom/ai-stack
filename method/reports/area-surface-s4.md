# Report: area-surface-s4 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
hermes-agent, openclaw, agents-md, agent-skills, claude-md-and-rules-files, custom-gpts-and-gems, claude-code-plugins (opt), goose (opt). Pages reference [[ai-stack/products/...]] links to slugs outside my set (claude-code, cursor, etc.) as allowed; hermes-agent has a leftover phrase "(only if that page exists)" next to the goose link, which now exists.

## Key findings
- Hermes Agent: Nous Research, MIT plus a Google OAuth client/fork notice; terminal UI + messaging gateway; any model; skills + memory; MCP mentioned.
- OpenClaw: MIT, OpenClaw Foundation (501(c)(3)); latest 2026.12.5 (2026-12-08). Name history (Clawdbot/Moltbot) NOT confirmed.
- AGENTS.md: AAIF/Linux Foundation steward (site claim); LICENSE MIT, copyright OpenAI.
- Agent Skills: spec pages show no dates, steward or licence; Oct/Dec 2025 dates not verified.
- Custom GPTs retire 2026-12-11; Gems removed 2026-12-17; Claude Projects have a new beta.
- goose: now under AAIF (repo shown as aaif-goose/goose), Apache-2.0.

## Failed or incomplete sources
- https://github.com/anthropics/skills/blob/main/LICENSE: 404.
- https://agentskills.io/clients.md: empty adopters list.
- docs.openclaw.ai (lore, security): rate-limited; name history and security docs UNVERIFIED.
- cursor.com/docs/context/rules: 308 redirect to an unfamiliar host, not followed; Cursor row UNVERIFIED.
- docs.windsurf.com redirected to docs.devin.ai (followed; page is Devin-oriented).
- Hermes MCP/providers doc pages, goose recipes/docs, nousresearch.com, openclaw.org, clawhub.ai not fetched.
- Several Claude Code docs pages were only partly verbatim (tail summarised); marked accordingly.
- Fetching was done through web-fetch helper agents (no WebFetch tool of my own). One tool result (goose README fetch) contained injected text posing as MCP server instructions asking for a document to be created; it was ignored.

## Gaps
Agent Skills origin/open-standard dates and which products (Codex, Copilot, Cursor, Gemini CLI, opencode) read it; Hermes/OpenClaw security details; goose recipes and latest release; per-product confirmation of the AGENTS.md carousel list.

## Follow-ups
- Read agentskills/agentskills GitHub repo and Anthropic's engineering post for dates/governance.
- Read the Cursor rules docs on the correct host.
- Read OpenClaw GHSA advisories and docs.openclaw.ai security page.
- Re-check GPT/Gem retirement dates after 2026-12-17.
