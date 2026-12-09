# Researcher brief: area-platforms-s1 (hyperscaler agent platforms)

You are researcher area-platforms-s1 for the AI Stack wiki, area area-platforms (L6 Managed agent platform).
Working dir: <workdir>. Today is 2026-12-08. Read context/page-format.md and
context/taxonomy.md first. Write one product page per item below into wiki/ai-stack/products/<slug>.md, exactly
in the page format. Use the slug given; `ls wiki/ai-stack/products` first and extend an existing file instead of
duplicating.

## Rules
- Do the work yourself. Never start agents, never use the Task tool. One plain command per Bash call (no `;`,
  `&&`, pipes, `2>&1`). Write only inside wiki/ai-stack/ and reports/. Paths relative to the working dir.
- Primary sources first (vendor docs, API references, pricing pages, GitHub). Every claim gets a source URL and
  access date 2026-12-08, marked VERIFIED (read in a primary source), SECONDARY (news/blog), MARKETING (vendor claim
  with no technical doc). A failed/404 source = UNVERIFIED, never "not supported".
- Never invent a product, feature, version, price or date. A gap is "unknown".
- Compare only within one layer. A vendor is never a peer of a product. No marketing adjectives.

## Items (slug | product | expected layer | what to pin down | start URLs)
1. bedrock-agentcore | Amazon Bedrock AgentCore | L6 | ONE page covering Runtime, Memory, Gateway, Identity, Browser,
   Code Interpreter, Observability (plus Policy/Evaluations if they exist) as components, each with GA/preview and
   date; deployment unit (container / code zip), session isolation (microVM per session?), max session length,
   framework-agnostic, MCP/A2A support, regions, pricing unit (pricing page). |
   https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html ,
   https://aws.amazon.com/bedrock/agentcore/pricing/
2. bedrock-agents | Amazon Bedrock Agents (the older, declarative agents) | L6 | CreateAgent / alias / InvokeAgent
   lifecycle, action groups, knowledge bases, memory, status Dec 2026, relation to AgentCore. |
   https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html
3. gemini-enterprise-agent-runtime | Gemini Enterprise Agent Runtime (formerly Vertex AI Agent Engine; VERIFY the
   current name in Google Cloud docs and give the rename date with a source; if the current name differs, use it
   as title and keep the slug) | L6 | deploy ADK/LangGraph/other agents, sessions, Memory Bank, code execution,
   pricing unit (vCPU-hour / GiB-hour?), A2A, regions. |
   https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview
4. gemini-enterprise | Gemini Enterprise (formerly Google Agentspace) | L1 or L6 (test it) | rename date, agent
   designer / agent gallery, can customers deploy their own agents (ADK / A2A registration), pricing per seat. |
   https://cloud.google.com/gemini-enterprise
5. azure-ai-foundry-agent-service | Foundry Agent Service (Microsoft Foundry; VERIFY current name: Azure AI Foundry
   Agent Service -> Microsoft Foundry Agent Service?) | L6 | prompt agents vs hosted agents (containers), threads /
   conversations, tools (MCP, OpenAPI, Bing grounding, code interpreter), agent identity (Entra Agent ID), A2A,
   pricing. | https://learn.microsoft.com/en-us/azure/ai-foundry/agents/overview
6. copilot-studio | Microsoft Copilot Studio | L6 or L1 (test it) | agents as resources, publish channels, autonomous
   triggers, MCP, computer use, billing unit (Copilot Credits / messages). |
   https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio

## The L6 test: apply it STRICTLY, per product, with evidence (verbatim from the area brief)
A product is L6 only with PRIMARY-DOC evidence for all three:
 (T1) the provider operates an agent-specific execution service (not just inference);
 (T2) a documented deploy / invoke / operate lifecycle of agents as service resources (create/deploy an agent,
      invoke it by id/endpoint, version/update/delete it);
 (T3) at least one agent-ops facility beyond inference (sessions/memory, agent identity, tool execution, tracing).
Missing evidence = "unresolved", NOT failed. Each product page carries, right after "Where it sits", a section:
```
## L6 test
| test | verdict (met / not met / unresolved) | evidence (quote or paraphrase) | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | | | |
| T2 agent lifecycle as service resource | | | |
| T3 agent-ops facility beyond inference | | | |
Verdict: L6 / boundary (which other layer and why) / unresolved
```
Frontmatter `layer:` is L6 only when all three are met. Otherwise set the layer the product really is (L7 for a
model API with hosted tools, L1 for an app with cloud agents, L5 for a generic durable-execution or sandbox
service, L3 for a framework) and add `l6_test: boundary` or `l6_test: unresolved` as an extra frontmatter key
(L6 products get `l6_test: met`).

## Per page
350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity, vendor)
plus l6_test; first paragraph: what it is, who runs it, what it is NOT (e.g. AgentCore is not Amazon Bedrock the
model API; Agent Runtime is not Vertex AI the model platform; the SDK that deploys to it is L3); "Where it sits";
"L6 test"; a Capabilities table of 5-9 rows (capability | detail | evidence | source URL + 2026-12-08) that ALSO
covers these comparison fields where known: what you deploy (code container / framework object / declarative
config), frameworks accepted, session isolation and max session length, memory, identity/auth, tool gateway / MCP,
observability, A2A, pricing unit (from the pricing page only), regions; "Limits and gotchas"; "Run it locally?";
"Sources" (3-6 URLs, primary first). Maturity carries a date and source (per component for AgentCore).
Check the CURRENT name, owner, status as of December 2026; renames are common: give old and new name with a dated
source, keep the slug. If you cannot confirm a product from a primary source, write a short stub saying so.

## Links
Wikilinks only as [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l1-application, l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform,
l7-model-api-gateway, l13-driver-os-container, l14-compute-infrastructure.
Product slugs you may link: your own six items; claude-managed-agents, openai-agentkit, langgraph-platform,
agentforce, watsonx-orchestrate, databricks-agent-bricks, snowflake-cortex-agents (L6 neighbours);
amazon-bedrock, vertex-ai, azure-ai-foundry-models, gemini-api (L7); strands-agents, google-adk, langgraph, crewai,
microsoft-agent-framework, semantic-kernel, openai-agents-sdk (L3); mcp, a2a, otel-genai (L4); e2b, browserbase,
mem0 (L5); microsoft-365-copilot, gemini-app (L1); firecracker (L13). Everything else: plain text.
Alternatives (same layer only) should link L6 neighbours.

## Work
Work in list order. Write each page as soon as you have enough, then go on. Budget is tight (cap $3.5): at most ~6
fetches per product. Finish with reports/area-platforms-s1.md (pages written, the L6 verdict table "product | T1 |
T2 | T3 | verdict", sources that failed, gaps). Your final reply: the report text.
