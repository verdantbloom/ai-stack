# Report: area-surface-s2 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
claude-code, openai-codex, gemini-cli, aider, opencode, cline, devin. All with 8 frontmatter keys, role app.

## Notable findings
- Gemini CLI: README (2026-12-08) says it is now enterprise Code Assist only; free/Google AI Pro/Ultra moved to Antigravity CLI on 2026-06-18; not tuned for Gemini 4+. Antigravity CLI deserves its own L1 page (follow-up).
- opencode: canonical repo now anomalyco/opencode (sst URL redirects); MIT; vendor set to "anomaly".
- Codex: docs moved to learn.chatgpt.com (developers.openai.com/codex/llms.txt returned that index). Codex CLI Apache-2.0; `--oss` with Ollama/LM Studio; custom providers need Responses API.
- Claude Code: LICENSE.md is all-rights-reserved, proprietary despite public repo. Docs now cover Slack via "Claude Tag", Bedrock, Foundry, Vertex ("Google Cloud's Agent Platform").
- Devin: now a family (cloud Devin, Devin CLI, Devin Desktop with legacy Windsurf Enterprise plans).
- Cline: now CLI, desktop, VS Code, JetBrains (closed), SDK; Apache-2.0.

## Gaps / UNVERIFIED
- Aider: LiteLLM claim and MCP absence not verified (README only); latest release date unknown.
- opencode: AGENTS.md support not verified; Ollama section not read.
- Gemini CLI: Zed ACP integration not confirmed (ACP flag verified); free-tier details moved elsewhere.
- Devin: cloud model(s), pricing, Windsurf acquisition text not read in docs; self-hosting unknown.
- Cline: MCP marketplace current status not checked; docs.cline.bot not fetched.
- Claude Code: plugins/subagents/hooks pages not read individually (overview only); Claude Tag page not read.
- Codex: AGENTS.md/MCP/skills pages confirmed by index only.
- Failed sources: none returned 404. Some curl outputs were HTML (opencode docs, aider docs) and were grepped for facts only.
- Links to cursor, windsurf, agent-client-protocol etc. assume other agents create those pages.

## Follow-ups
- Add Antigravity CLI page; Roo Code / Kilo Code as plain mentions only; Claude Tag; Devin Desktop vs Windsurf relationship; Codex "ChatGPT Work" naming.
