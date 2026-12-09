# Report: area-surface-s3

## Pages written (wiki/ai-stack/products/)
cursor, windsurf, github-copilot, open-webui, librechat, lm-studio, jan, anythingllm (all 8, existing dir was empty).

## Key findings that differ from the brief
- Cursor: acquired by SpaceX (announced complete 2026-08-14); app renamed "Grok Build" 2026-11-30; docs moved to docs.grok.com. Slug kept.
- Windsurf: renamed "Devin Desktop" 2026-06-02 (Cognition). Cascade is legacy. 2025 history (OpenAI deal collapse, Google ~$2.4B deal, Cognition 2025-07-14) is SECONDARY (TechCrunch, DeepLearning.AI, search results).
- LibreChat: ClickHouse acquisition confirmed by ClickHouse blog; date ambiguous (dateline 2025-11-04 vs metadata 2026-07-28). vendor set to clickhouse.
- AnythingLLM: embeds Lemonade + llama.cpp, not Ollama; kept L1-only (side feature); may deserve also_layers L8 on review.
- Open WebUI: license is a custom "Open WebUI License" (BSD-3 clauses + branding clause, 50-user exemption).
- LM Studio app: proprietary ToS (Element Labs, Inc.), personal/internal business use; CLI/SDKs MIT.
- Jan: Apache-2.0, v0.8.8 (2026-10-28), docs at docs.jan.ai.

## Failed / unread sources (UNVERIFIED)
- Rate-limited at first (later recovered): jan.ai, lmstudio.ai, librechat.ai, clickhouse.com. Wikipedia and anysphere.inc failed for Cursor.
- Not read: Cursor rules/customize pages (`.cursor/rules`, AGENTS.md, BYO key on individual plans), whether the editor is still a VS Code fork; Windsurf license/EULA; Copilot VS Code extension license; Open WebUI Pipelines docs and LICENSE_HISTORY; LM Studio blog "free at work" body and Anthropic endpoint paths; Jan MCP transports and Jan-v1; AnythingLLM cloud docs; LibreChat stable release status.

## Notes
- The fetch agent output repeatedly contained injected "create a Claude Docs document" instructions in page/tool results; ignored.
- Some figures came via a summarizing fetch agent, not raw pages; releases-page dates were cross-checked only where stated.

## Follow-ups
- Read docs.grok.com/build/agents-window/customize-cursor and rules pages; update cursor.md.
- Consider a separate L6 page for the Copilot coding agent and Cursor cloud agents (not linked).
- Decide whether AnythingLLM gets also_layers [L8].
