# Report: area-platforms-s4 (enterprise SaaS and data-platform agents)
Date 2026-12-08. Fetches done with plain `curl` (no agents). Note: a browser-style User-Agent made developer.salesforce.com return 403; plain curl worked.

## Pages written (wiki/ai-stack/products/)
agentforce, watsonx-orchestrate, databricks-agent-bricks, snowflake-cortex-agents, servicenow-ai-agents (stub), oci-generative-ai-agents, relevance-ai.

## L6 verdicts
| product | T1 | T2 | T3 | verdict |
|---|---|---|---|---|
| agentforce | met | met (deploy-between-orgs metadata not read) | met | L6 |
| watsonx-orchestrate | met | met | met | L6 |
| databricks-agent-bricks | met | met | met | L6 |
| snowflake-cortex-agents | met | met (update/ALTER, versioning not read) | met | L6 |
| servicenow-ai-agents | unresolved | unresolved | unresolved | unresolved (stub; layer L1 provisional) |
| oci-generative-ai-agents | met | met | met | L6 |
| relevance-ai | met | unresolved | met | boundary (L1, SDK exists) |

## Findings worth noting
- Databricks: docs (Nov 2026) now call Agent Bricks "the agent developer platform" with Agent Runtime (Databricks Apps based), Databricks Sandbox, memory/sessions on Lakebase, Unity Gateway. `agents.deploy()` on Model Serving is legacy; Databricks recommends the Agent Bricks CLI for new agents. Page merges both.
- Snowflake docs now name "Snowflake CoWork" and Cortex Code as agent UIs; the "Snowflake Intelligence" rename is UNVERIFIED.
- IBM ADK supports Agentforce, watsonx.ai, watsonx Assistants and A2A external agents: useful cross-platform interoperability fact.
- Salesforce pricing (pricing page): Flex Credits $500/100k, Conversations $2, user licence $5/user/month.

## Sources that failed or were not read
- developer.salesforce.com with browser User-Agent: 403 (worked without). Atlas, Testing Center, metadata deploy-between-orgs docs not read.
- Guessed Databricks URLs 404 (.../agent-bricks/agent-runtime, pricing page); Databricks pricing and GA/preview per feature not read.
- Snowflake .../cortex-agents-costs.md 404; Consumption Table PDF not read; GA date not found.
- ServiceNow docs (JS shell), product page 403.
- IBM: no pricing page read; OCI: no pricing, IAM, model selection pages read; Relevance: no API reference for agent CRUD.

## Gaps
Pricing for IBM, Databricks, OCI, Snowflake rates; A2A support status for Agentforce, Databricks, Snowflake, OCI; memory details (long-term) for most; GA dates.

## Follow-ups
- Read Salesforce metadata/Agentforce DX docs (agents as metadata) and Testing Center; Databricks pricing and Agent Bricks "what is" page; Snowflake CREATE AGENT / ALTER AGENT reference and Consumption Table; ServiceNow via a browser-capable fetch; OCI pricing and IAM; Relevance REST API for agent create/delete.
- Helper script reports/_strip.py (HTML-to-text) can be deleted.
