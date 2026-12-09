# Researcher brief: area-platforms-s4 (enterprise SaaS and data-platform agents)

You are researcher area-platforms-s4 for the AI Stack wiki, area area-platforms (L6 Managed agent platform).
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
- Compare only within one layer. A vendor is never a peer of a product. No marketing adjectives (these vendors use
  many; mark unsupported claims MARKETING).

## Items (slug | product | expected layer | what to pin down | start URLs)
1. agentforce | Salesforce Agentforce (Agent Builder / Agentforce Builder, Atlas reasoning engine, Agent API,
   topics/actions, Agentforce 360 naming?) | L6 or boundary | agents as metadata resources deployable between orgs,
   Agent API sessions, testing center, observability, pricing unit (Flex Credits / per conversation). |
   https://developer.salesforce.com/docs/einstein/genai/guide/agent-api.html ,
   https://www.salesforce.com/agentforce/pricing/
2. watsonx-orchestrate | IBM watsonx Orchestrate (Agent Development Kit, agent catalog, deploy via ADK CLI) | L6 |
   import/deploy agents (YAML / Python), native vs external agents (A2A?), invoke via API, observability, pricing
   unit. | https://developer.watson-orchestrate.ibm.com/ , https://www.ibm.com/docs/en/watsonx/watson-orchestrate
3. databricks-agent-bricks | Databricks Agent Bricks and Mosaic AI Agent Framework (one page; Model Serving
   endpoints for agents, agents.deploy(), MLflow tracing, review app) | L6 | name status Dec 2026, what is GA vs
   preview, pricing unit (DBU). | https://docs.databricks.com/aws/en/generative-ai/agent-bricks/ ,
   https://docs.databricks.com/aws/en/generative-ai/agent-framework/deploy-agent
4. snowflake-cortex-agents | Snowflake Cortex Agents (agent objects created with CREATE AGENT, REST run API,
   threads, Cortex Analyst/Search tools, Snowflake Intelligence) | L6 | GA date, agent object lifecycle, pricing
   (credits per tokens?). | https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents
5. (optional, if budget) servicenow-ai-agents | ServiceNow AI Agents (AI Agent Studio, AI Agent Orchestrator, AI
   Control Tower) | test it | https://www.servicenow.com/docs/ (search "AI Agent Studio")
6. (optional, if budget) oci-generative-ai-agents | OCI Generative AI Agents (Oracle Cloud) | test it |
   https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/home.htm
7. (optional, if budget) relevance-ai | Relevance AI (agent builder SaaS) | test it | https://relevanceai.com/docs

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
(L6 products get `l6_test: met`). An enterprise suite where the customer builds and invokes its own agents by API
can be L6; one where the customer can only switch on the vendor's agents is L1.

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
Layer slugs: l1-application, l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform,
l7-model-api-gateway.
Product slugs you may link: your own items (optional ones only if you wrote them); bedrock-agentcore,
gemini-enterprise-agent-runtime, gemini-enterprise, azure-ai-foundry-agent-service, copilot-studio,
claude-managed-agents (L6 neighbours); langgraph, langchain, openai-agents-sdk, llamaindex, crewai (L3); mcp, a2a,
otel-genai (L4); langsmith (L5); amazon-bedrock, azure-ai-foundry-models, openai-api, anthropic-api (L7).
Everything else: plain text.

## Work
Work in list order. Write each page as soon as you have enough, then go on. Budget is tight (cap $3.5): at most ~6
fetches per product. Finish with reports/area-platforms-s4.md (pages written, the L6 verdict table "product | T1 |
T2 | T3 | verdict", sources that failed, gaps). Your final reply: the report text.
