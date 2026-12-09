# Researcher brief: area-platforms-s3 (framework-vendor clouds and durable runtimes)

You are researcher area-platforms-s3 for the AI Stack wiki, area area-platforms (L6 Managed agent platform).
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
1. langgraph-platform | LangSmith Deployment (formerly LangGraph Platform; give the rename date with a source) | L6 |
   deploy a LangGraph graph as assistants/threads/runs via Agent Server API, cron, store (memory), cloud / hybrid /
   self-hosted options, pricing unit (per node executed? per deployment-minute?), A2A / MCP endpoints. Distinguish
   from LangGraph (L3) and LangSmith observability (L5). | https://docs.langchain.com/langsmith/deployments ,
   https://www.langchain.com/pricing
2. cloudflare-agents | Cloudflare Agents (Agents SDK on Durable Objects / Workers) | L6 or boundary | is it an
   agent-specific execution service (each agent = a Durable Object instance addressed by name/id, state, scheduling,
   WebSockets, MCP server hosting) or a framework + generic serverless (L3 + L14/L5)? decide with evidence; pricing
   unit (Workers / Durable Objects pricing). | https://developers.cloudflare.com/agents/ ,
   https://github.com/cloudflare/agents
3. letta-cloud | Letta Cloud (hosted Letta; vs the open-source Letta server = L3 slug letta) | L6 | agents as
   persistent server-side resources with ids, memory blocks, tools, API; pricing; status Dec 2026. |
   https://docs.letta.com/ , https://www.letta.com/pricing
4. crewai-amp | CrewAI AMP (Agent Management Platform; formerly CrewAI Enterprise; give rename date with source) |
   L6 | deploy crews (from GitHub / Crew Studio), kickoff by API, tracing, cloud vs on-prem (factory), pricing
   unit (executions?). Distinguish from CrewAI framework (L3). | https://docs.crewai.com/en/enterprise/introduction
5. temporal | Temporal (Temporal Cloud and the open-source server) | expected L5 boundary (durable execution, not
   agent-specific) | does Temporal now ship anything agent-specific (OpenAI Agents SDK integration, AI cookbook)?
   it is still generic workflows; pricing unit of Temporal Cloud (Actions). | https://docs.temporal.io/ ,
   https://temporal.io/pricing
6. (optional, if budget) inngest | Inngest (durable functions; AgentKit by Inngest) | expected L5 boundary |
   https://www.inngest.com/docs
7. (optional, if budget) trigger-dev | Trigger.dev (background jobs for AI agents) | expected L5 boundary |
   https://trigger.dev/docs
8. (optional, if budget) restate | Restate (durable execution, agent SDK integrations) | expected L5 boundary |
   https://docs.restate.dev/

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
(L6 products get `l6_test: met`). Note: a self-hostable product can still be L6 for its managed offering; set
operated_by to hybrid if both exist and say which offering the test applies to.

## Per page
350-700 words; frontmatter with all 8 keys (title, layer, also_layers, role, operated_by, license, maturity, vendor)
plus l6_test; first paragraph: what it is, who runs it, what it is NOT; "Where it sits"; "L6 test"; a Capabilities
table of 5-9 rows (capability | detail | evidence | source URL + 2026-12-08) that ALSO covers these comparison
fields where known: what you deploy (code container / framework object / declarative config), frameworks accepted,
session isolation, memory, identity/auth, tool gateway / MCP, observability, A2A, pricing unit (from the pricing
page only), regions; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary first). Maturity carries
a date and source. Check the CURRENT name and status as of December 2026; if renamed, give old and new name with a
dated source and keep the slug. If you cannot confirm a product from a primary source, write a short stub.

## Links
Wikilinks only as [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform,
l7-model-api-gateway, l13-driver-os-container, l14-compute-infrastructure.
Product slugs you may link: your own items (optional ones only if you wrote them); bedrock-agentcore,
gemini-enterprise-agent-runtime, azure-ai-foundry-agent-service, claude-managed-agents, openai-agentkit (L6
neighbours); langgraph, langchain, letta, crewai, openai-agents-sdk, pydantic-ai, vercel-ai-sdk, mastra (L3); mcp,
a2a (L4); langsmith, mem0, zep, e2b (L5); cloudflare-ai-gateway (L7); kubernetes, docker (L13); modal (L14).
Everything else: plain text.

## Work
Work in list order. Write each page as soon as you have enough, then go on. Budget is tight (cap $3.5): at most ~6
fetches per product. Finish with reports/area-platforms-s3.md (pages written, the L6 verdict table "product | T1 |
T2 | T3 | verdict", sources that failed, gaps). Your final reply: the report text.
