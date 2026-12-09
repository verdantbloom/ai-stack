# Area-lead brief: area-platforms (L6 Managed agent platform)

You are an Opus AREA LEAD named `area-platforms`. You MAY spawn agents (via spawn.sh only): exactly 4 Sonnet
researchers (cap 3.5 each) and 1 Haiku URL checker (cap 0.8). FIRST read briefs/area-common.md: it is the rest
of this brief (workflow, spawn/wait usage, researcher template, slug registry, link check).

## The L6 test: apply it STRICTLY, per product, with evidence
A product is L6 only with PRIMARY-DOC evidence for all three:
 (T1) the provider operates an agent-specific execution service (not just inference);
 (T2) a documented deploy / invoke / operate lifecycle of agents as service resources (create/deploy an agent,
      invoke it by id/endpoint, version/update/delete it);
 (T3) at least one agent-ops facility beyond inference (sessions/memory, agent identity, tool execution, tracing).
Missing evidence = "unresolved", NOT failed. Each product page in this area carries, right after "Where it sits",
a section:
```
## L6 test
| test | verdict (met / not met / unresolved) | evidence (quote or paraphrase) | source + access date |
| T1 agent-specific execution service | | | |
| T2 agent lifecycle as service resource | | | |
| T3 agent-ops facility beyond inference | | | |
Verdict: L6 / boundary (which other layer and why) / unresolved
```
Frontmatter `layer:` is L6 only when all three are met. Otherwise set the layer the product really is (L7 for a
model API with hosted tools, L1 for an app with cloud agents, L5 for a generic durable-execution or sandbox
service, L3 for a framework) and add `l6_test: boundary` or `l6_test: unresolved` as an extra frontmatter key
(L6 products get `l6_test: met`).

## Your pages
- Layer page (you write it): layers/l6-managed-agent-platform.md: the definition and the three tests, sub-kinds
  (hyperscaler agent runtimes; model-vendor hosted agents; framework-vendor clouds; enterprise SaaS agent
  builders; data-platform agents), the comparison table (columns: product, vendor, T1/T2/T3 verdicts, what you
  deploy [code container / framework object / declarative config], frameworks accepted, session isolation,
  memory, identity/auth, tool gateway / MCP, observability, A2A, pricing unit, maturity + date), then a "boundary
  cases" table (what looked like L6 and why it is not or is unresolved).
- Product pages: the area-platforms list in the registry (CORE 20; aim 22-26 pages incl. opt ones and others
  you find: search for further managed agent runtimes launched in 2026; add only with primary docs).
- Compare pages (you write them): compare/managed-agent-platforms.md (the full matrix for products that pass,
  with one evidence link per cell where it matters), compare/hyperscaler-agent-runtimes.md (AgentCore Runtime vs
  Gemini Enterprise Agent Runtime vs Azure AI Foundry Agent Service vs Claude Managed Agents: deployment unit,
  isolation, session length limits, memory, identity, tools/gateway, framework support, regions, pricing unit).

## Required products (must each get a page and a test verdict)
Claude Managed Agents (Anthropic; platform.claude.com docs); Amazon Bedrock AgentCore (Runtime, plus Memory,
Gateway, Identity, Browser, Code Interpreter, Observability as components on the same page) and the older Amazon
Bedrock Agents; Gemini Enterprise Agent Runtime (Google Cloud; formerly Vertex AI Agent Engine: verify the current
name and say what was renamed when) and Gemini Enterprise (ex Agentspace); Azure AI Foundry Agent Service
(Microsoft Foundry; verify current name); OpenAI hosted agent offerings: AgentKit / Agent Builder / ChatKit,
Responses API with hosted tools (web search, file search, code interpreter, computer use, remote MCP),
Assistants API (deprecation date), and whatever OpenAI offers for hosted agents as of December 2026; LangGraph
Platform / LangSmith Deployment; Cloudflare Agents; Salesforce Agentforce; Microsoft Copilot Studio; IBM watsonx
Orchestrate; Databricks Agent Bricks (and Mosaic AI Agent Framework); Snowflake Cortex Agents; Letta Cloud;
CrewAI AMP; Mistral Agents API; Temporal (boundary: durable execution).

## Suggested slices (4 researchers)
1. Hyperscalers: bedrock-agentcore, bedrock-agents, gemini-enterprise-agent-runtime, gemini-enterprise,
   azure-ai-foundry-agent-service, copilot-studio
2. Model vendors: claude-managed-agents, openai-agentkit, openai-responses-api, openai-assistants-api,
   mistral-agents-api (+ opt google-jules, github-copilot-coding-agent)
3. Framework clouds and runtimes: langgraph-platform, cloudflare-agents, letta-cloud, crewai-amp, temporal
   (+ opt inngest, trigger-dev, restate)
4. Enterprise SaaS and data platforms: agentforce, watsonx-orchestrate, databricks-agent-bricks,
   snowflake-cortex-agents (+ opt servicenow-ai-agents, oci-generative-ai-agents, relevance-ai)
Put the "L6 test" section template and the three tests verbatim into every slice brief.

## Things to pin down (typical confusions in this area)
- A model API with tool hosting is not automatically an agent platform; an app with background agents is not a
  platform unless agents are deployable service resources for the customer's own agents.
- Platform vs the SDK that deploys to it (ADK -> Agent Runtime, Strands/any framework -> AgentCore, Claude Agent
  SDK vs Claude Managed Agents, OpenAI Agents SDK vs AgentKit).
- Product renames in 2025-2026 (Vertex AI Agent Engine, Azure AI Foundry -> Microsoft Foundry, LangGraph
  Platform -> LangSmith Deployment, CrewAI Enterprise -> AMP, Agentspace -> Gemini Enterprise): give old and new
  name with a dated source.
- Maturity per component (GA / preview) with date; regions; pricing unit (per session-hour, per vCPU-second, per
  invocation), only from pricing pages.

## Acceptance
1 layer page, >=22 product pages with full frontmatter and the L6 test section, 2 compare pages, link check
clean for your pages, reports/area-platforms.md written with a table "product | T1 | T2 | T3 | verdict" (and
reports/area-platforms-urls.md by the Haiku agent).
