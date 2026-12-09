# Report: area-platforms (L6 Managed agent platform), 2026-12-08

## Pages written
- Layer page: wiki/ai-stack/layers/l6-managed-agent-platform.md. It has the definition, the three tests, sub-kinds,
  an SDK-vs-platform table, a renames table, a comparison table with all required columns for the 17 products that
  passed, and a boundary-cases table with 14 rows.
- Compare pages: compare/managed-agent-platforms.md (two matrices covering all 17 L6 products, with evidence links
  for isolation and pricing) and compare/hyperscaler-agent-runtimes.md (AgentCore vs Gemini Enterprise Agent Runtime
  vs Foundry Agent Service vs Claude Managed Agents, 13 dimensions).
- Product pages: 31, all with the full 8-key frontmatter plus `l6_test` and the "L6 test" section.
  - Researchers s1-s4 wrote 29 pages: all 20 CORE slugs, the opt slugs google-jules, github-copilot-coding-agent,
    inngest, trigger-dev, restate, servicenow-ai-agents (stub), oci-generative-ai-agents and relevance-ai, plus a new
    slug, openai-agents-api.
  - I wrote two new slugs from my 2026 search: digitalocean-managed-agents and alibaba-cloud-agentrun.

## L6 verdicts
| product | T1 | T2 | T3 | verdict |
|---|---|---|---|---|
| bedrock-agentcore | met | met | met | L6 |
| bedrock-agents | met | met | met | L6 (Classic, closed to new customers 2026-07-30) |
| gemini-enterprise-agent-runtime | met | met | met | L6 |
| azure-ai-foundry-agent-service | met | met | met | L6 |
| alibaba-cloud-agentrun (new) | met | met | met | L6 |
| digitalocean-managed-agents (new) | met | met | met | L6 (public preview) |
| oci-generative-ai-agents | met | met | met | L6 |
| claude-managed-agents | met | met | met | L6 (beta) |
| openai-agents-api (new) | met | met | met | L6 (beta) |
| mistral-agents-api | met | met | met | L6 (Managed Agents, public preview) |
| langgraph-platform (LangSmith Deployment) | met | met | met | L6 |
| letta-cloud | met | met | met | L6 |
| crewai-amp | met | met | met | L6 |
| agentforce | met | met | met | L6 |
| watsonx-orchestrate | met | met | met | L6 |
| databricks-agent-bricks | met | met | met | L6 |
| snowflake-cortex-agents | met | met | met | L6 |
| openai-responses-api | not met | not met | met | boundary, L7 |
| openai-assistants-api | unresolved | unresolved | unresolved | unresolved, L7 (retired 2026-08-26) |
| openai-agentkit | unresolved | unresolved | unresolved | boundary, L1 (Agent Builder shut down 2026-11-30) |
| copilot-studio | met | unresolved | met | unresolved, L1 |
| gemini-enterprise | unresolved | unresolved | unresolved | boundary, L1 |
| cloudflare-agents | unresolved | not met | met | boundary, L3 (also L5) |
| temporal | not met | not met | unresolved | boundary, L5 |
| inngest | not met | not met | met | boundary, L5 |
| trigger-dev | unresolved | unresolved | met | unresolved, L5 |
| restate | not met | not met | unresolved | boundary, L5 |
| google-jules | met (own agent) | not met | met | boundary, L1 |
| github-copilot-coding-agent | met (own agent) | unresolved | met | boundary, L1 |
| relevance-ai | met | unresolved | met | unresolved, L1 |
| servicenow-ai-agents | unresolved | unresolved | unresolved | unresolved, L1 (stub) |

## Products added or dropped
- Added **openai-agents-api**. OpenAI's current hosted-agent product runs the Codex harness, with saved agents
  referenced by `agent_id`, sessions, and the beta header `OpenAI-Beta: agents=v1`. It replaced Agent Builder, so
  other areas should link it for "OpenAI hosted agents".
- Added **digitalocean-managed-agents**: Harness Runtime plus Action Gateway, public preview since 2026-09-21,
  verified in DigitalOcean docs.
- Added **alibaba-cloud-agentrun**: AgentRun serverless agent runtime on Function Compute, verified in Alibaba Cloud
  docs. Its maturity is unknown.
- Dropped nothing. cursor-background-agents (opt) was not written because it is an L1 feature and no budget was spent on it.

## Worst confusions and how I resolved them
1. **OpenAI AgentKit.** The brief expected it on L6, but Agent Builder shut down on 2026-11-30 and only ChatKit, a
   UI kit, remains. The researcher had left `layer: L6` with `l6_test: boundary`, so I moved it to L1 (role app,
   maturity deprecated). I also repointed the "Alternatives" lines of four L6 pages from AgentKit to the Agents API.
2. **Frontmatter vocabulary.** Researchers used free text for `operated_by` (for example "AWS (managed service)") and
   invented roles such as `managed-agent-platform` or `low-code-agent-builder`. I normalized all 31 pages to the
   taxonomy values and kept the original text as a YAML comment.
3. **also_layers listed L6 on products that did not pass** (copilot-studio, relevance-ai, servicenow-ai-agents,
   openai-assistants-api). I removed it, since `l6_test: unresolved` already records the open question.
4. **Renames.** Agent Runtime was renamed on 2026-04-22 (VERIFIED). The renames of Agentspace, LangGraph Platform
   and CrewAI Enterprise, and the Microsoft Foundry rename date, rest on SECONDARY sources only. All are in a table
   on the layer page.
5. **Mistral.** The slug's product changed. Agents API v1 is "about to be deprecated", and the current product is
   Managed Agents with the Agents SDK. The page covers both under the old slug.

## Weak pages
- servicenow-ai-agents is a stub: no primary doc was readable.
- alibaba-cloud-agentrun: memory, sandbox limits and pricing are UNVERIFIED (search excerpts only); maturity unknown.
- Pricing was not read for oci-generative-ai-agents, watsonx-orchestrate, databricks-agent-bricks, mistral-agents-api
  or bedrock-agents. The Foundry hosted-agent rates show as "$-" placeholders on Microsoft's page.
- Max session length is unknown for Agent Runtime, Foundry, Claude Managed Agents and the OpenAI Agents API.
- A2A is unknown for most platforms.
- copilot-studio relies partly on SECONDARY sources (search results only).

## URL check (reports/area-platforms-urls.md)
- 123 unique URLs: 112 returned 200 and 11 did not.
- DEAD (404), all three already marked "returned 404 (UNVERIFIED)" on their pages, so no edit was needed:
  - inngest llms.txt
  - the LangChain rename blog URL (a guessed URL)
  - Mistral agents_introduction
- UNCHECKED (403/401) are bot-blocking or auth, not dead:
  - 4 developer.salesforce.com pages (the s4 researcher read them with plain curl)
  - the Snowflake credit PDF
  - a TechCrunch article
  - the Jules API endpoint
- OTHER: the ServiceNow product page timed out.
- The two compare pages were not URL-checked: the checker ran before the hyperscaler page existed. Their URLs repeat
  ones from the product pages.
- Link check: clean for my pages. The only missing targets are otel-genai and openai-compatible-api, both CORE slugs
  of area-protocols-tools that will exist later.

## Follow-ups
- **Lead, wikilinks inside tables:** my layer and compare pages use `[[slug|Name]]`, while other areas' compare pages
  use `[[slug\|Name]]`. The link-check regex reads the backslash as part of the slug and flags those links as
  missing. One convention should be fixed wiki-wide, depending on the renderer.
- Bedrock Managed Agents, an AWS service built on the OpenAI Agents API and linked from OpenAI docs: test it and
  compare it with AgentCore.
- Copilot Studio: read the Agents SDK / Direct Line docs for T2; if met, it moves to L6.
- Read the Salesforce agent-metadata (Agentforce DX) docs, the Snowflake CREATE/ALTER AGENT reference, and the
  Databricks, OCI and IBM pricing pages.
- Confirm rename dates from primary changelogs (LangChain, CrewAI, Microsoft Foundry, Agentspace).
- Area-frameworks: the Letta docs moved to "Letta Code" and an App Server, so the `letta` (L3) page may describe a
  stale server.
- Possible further 2026 entrants not checked: Google's "Managed Agents API" (secondary reports of a May 2026
  preview), and ChatGPT Workspace Agents (L1).
