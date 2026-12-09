# Report: area-platforms-s1 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
bedrock-agentcore.md, bedrock-agents.md, gemini-enterprise-agent-runtime.md, gemini-enterprise.md, azure-ai-foundry-agent-service.md, copilot-studio.md

## L6 verdicts
| product | T1 | T2 | T3 | verdict |
|---|---|---|---|---|
| bedrock-agentcore | met | met | met | L6 |
| bedrock-agents | met | met | met | L6 (legacy: "Agents Classic", closed to new customers 2026-07-30) |
| gemini-enterprise-agent-runtime | met | met | met | L6 |
| gemini-enterprise | unresolved | unresolved | unresolved | boundary, L1 (app; customer agents are hosted elsewhere and registered) |
| azure-ai-foundry-agent-service | met | met | met | L6 |
| copilot-studio | met | unresolved | met (partly SECONDARY) | unresolved, placed L1, also_layers L6 |

## Renames found (dated)
- Vertex AI -> Gemini Enterprise Agent Platform; Agent Engine -> Agent Runtime: 2026-04-22 (VERIFIED, Google release notes). API resource still `ReasoningEngine`.
- Agentspace -> Gemini Enterprise: 2025-10-09 (SECONDARY, search results of Google blog editor's note).
- Azure AI Foundry -> Microsoft Foundry: Learn docs confirm; exact day not found (Ignite Nov 2025 posts use the new name, SECONDARY).
- Bedrock Agents -> Bedrock Agents Classic: closed to new customers 2026-07-30 (VERIFIED, AWS docs).
- AgentCore: preview Jul 2025, GA Oct 2025 (day not given); Policy GA Mar 2026, Evaluations GA 2026-03-31 (SECONDARY title only), Harness GA Jul 2026, Registry GA Aug 2026 (VERIFIED, AWS release notes).

## Sources that failed or were thin
- https://cloud.google.com/gemini-enterprise/pricing: 404; https://cloud.google.com/gemini-enterprise redirected to a generic /gemini page. Gemini Enterprise per-seat prices therefore only SECONDARY and conflicting ($21 / $30 per TechCrunch vs $25 / $35 UK G-Cloud).
- Azure Foundry Agent Service pricing page returns "$-" placeholders; hosted-agent rates unknown.
- Search-only (not fetched): Google agent-locations page, Copilot Studio What's new, MCP/A2A channels page, Entra Agent ID pages.

## Gaps
- Max session length: Foundry hosted (only idle timeout 2-240 min known), Gemini Agent Runtime (only 7-day long-running ops), Copilot Studio.
- Session isolation mechanism for Gemini Agent Runtime and Foundry beyond "isolated from other sessions".
- Copilot Studio T2 (API-level agent lifecycle), regions, memory.
- Gemini Enterprise: memory, sessions, regions.
- Bedrock Agents: regions, pricing, MCP/A2A.
- Gemini Agent Runtime A2A maturity (one summary says preview).

## Follow-ups
- Check Copilot Studio Agents SDK / Direct Line docs for T2; may move it to L6.
- Compare page: managed-agent-platforms (AgentCore vs Agent Runtime vs Foundry); pricing units differ (vCPU-h/GB-h in all three).
- Layer pages must note that AgentCore Browser/Code Interpreter appear at L5 too.
- Verify wikilink targets exist (amazon-bedrock, vertex-ai, firecracker etc. are brief-given but not yet written).
