# Report: area-platforms-s2 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
claude-managed-agents, openai-agentkit, openai-agents-api (extra, not in brief), openai-responses-api, openai-assistants-api, mistral-agents-api, google-jules, github-copilot-coding-agent.

## L6 verdicts
| product | T1 | T2 | T3 | verdict |
|---|---|---|---|---|
| claude-managed-agents | met | met | met | L6 (beta, header managed-agents-2026-04-01) |
| openai-agents-api | met | met (agent versions unknown) | met | L6 (beta, OpenAI-Beta: agents=v1) |
| mistral-agents-api (now Managed Agents) | met | met | met | L6 (public preview; legacy v1 about to be deprecated) |
| openai-agentkit | unresolved | unresolved | unresolved | boundary; Agent Builder shut down 2026-11-30, ChatKit remains |
| openai-responses-api | not met | not met | met | boundary, L7 |
| openai-assistants-api | unresolved | unresolved | unresolved | retired (sunset 2026-08-26), L7 |
| google-jules | met (own agent) | not met | met | boundary, L1 |
| github-copilot-coding-agent | met (own agent) | unresolved | met | boundary, L1 |

## Key findings
- OpenAI: Agent Builder retired 2026-11-30; the hosted-agent product is now the Agents API (Codex harness managed by OpenAI; saved agents via `agent_id`; sessions; traces). Not in the brief; written as a new page. Wiki links to `openai-agents-api` should be added by the layer page owner.
- Assistants API: sunset 2026-08-26; deprecations table lists announcement 2025-08-26, footnote anchor says 2025-08-20 (OpenAI's own inconsistency).
- Mistral: old Agents API v1 is "about to be deprecated"; the current product is Managed Agents plus Agents SDK (`mistralai-agents`), deployable by `mistral agents deploy`/`serve`; defaults of 24h session / 4h idle.
- Claude Managed Agents: pricing $0.08/session-hour (running only) plus tokens; not ZDR/HIPAA eligible; self-hosted variant exists.

## Sources that failed
- https://docs.mistral.ai/agents/agents_introduction/ (404; docs restructured, used the /llms/ text mirror instead).
- Direct OpenAI platform.openai.com URLs were served in an alternate markdown form from developers.openai.com; no failures.
- Fetched with curl (no fetch tool); docs sites' .md or llms.txt variants.

## Gaps
- Max session length: Claude Managed Agents and OpenAI Agents API unknown. A2A unknown for all. Regions mostly unknown (Claude: `inference_geo` pin; OpenAI Agents API: US only).
- OpenAI Agents API agent versioning and "history stores" semantics not read; pricing numbers for Responses tools not read; Code Interpreter status in Responses unconfirmed.
- AgentKit launch date (Oct 2025), Connector Registry and Evals-for-agents status: not verified from primary docs.
- Mistral pricing and Mistral launch date (May 2025) not verified.
- Copilot custom agents, Jules plan limits/CLI not read.

## Follow-ups
- Check Bedrock Managed Agents (OpenAI's AWS service built on the Agents API, linked from OpenAI docs) and compare with bedrock-agentcore.
- Check Claude Managed Agents self-hosted docs and multiagent orchestration, dreams, MCP tunnels.
- Read OpenAI Agents API sessions/tracing/pricing sub-pages; Mistral deploy/lifecycle sub-pages for versions and pricing.
- Check ChatGPT Workspace Agents (L1) as the other Agent Builder migration target.
