# Researcher brief: area-platforms-s2 (model-vendor hosted agents)

You are researcher area-platforms-s2 for the AI Stack wiki, area area-platforms (L6 Managed agent platform).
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
1. claude-managed-agents | Claude Managed Agents (Anthropic) | L6 | what you create (agent / environment /
   session resources?), the API endpoints, container/sandbox per session, session length, tools (bash, files, web,
   MCP), memory, beta header / maturity + date, pricing unit (session-hour? tokens?). Distinguish from the Claude
   Agent SDK (L3, you host it) and the Anthropic API (L7). | https://platform.claude.com/docs/en/managed-agents/overview
   (if 404, search platform.claude.com/docs and docs.anthropic.com for "managed agents")
2. openai-agentkit | OpenAI AgentKit (Agent Builder, ChatKit, Connector Registry, Evals for agents) | L6 or boundary |
   is an Agent Builder workflow a hosted resource with an id that OpenAI runs and you invoke (workflow id via ChatKit
   / API)? versions/publish; launch date (Oct 2025) and maturity Dec 2026. Distinguish from the OpenAI Agents SDK (L3).
   Also check: what OpenAI offers for hosted agents as of December 2026 (any newer "agents" hosting product). |
   https://platform.openai.com/docs/guides/agents , https://platform.openai.com/docs/guides/agent-builder
3. openai-responses-api | OpenAI Responses API (hosted tools: web search, file search, code interpreter, computer
   use, remote MCP, image generation; Conversations API) | expected L7 with l6_test boundary; test it honestly |
   stored responses/conversations as state, hosted tool execution, background mode; but is there an agent resource? |
   https://platform.openai.com/docs/api-reference/responses , https://platform.openai.com/docs/guides/tools
4. openai-assistants-api | OpenAI Assistants API | was L6-like (assistants, threads, runs); deprecated: pin down the
   deprecation announcement date and the shutdown/sunset date from OpenAI docs; migration path to Responses /
   Conversations. maturity: deprecated (with date). | https://platform.openai.com/docs/assistants/migration ,
   https://platform.openai.com/docs/deprecations
5. mistral-agents-api | Mistral Agents API (La Plateforme) | L6 or boundary | agents created with an id, versions,
   conversations, built-in connectors (web search, code execution, image gen, document library), MCP, handoffs;
   launch date (May 2025) and maturity. | https://docs.mistral.ai/agents/agents_introduction/
6. (optional, if budget) google-jules | Google Jules (asynchronous coding agent) | expected L1, l6_test boundary
   (vendor's own agent, not a platform for customer agents); check Jules API. | https://jules.google/docs
7. (optional, if budget) github-copilot-coding-agent | GitHub Copilot coding agent | expected L1, l6_test boundary;
   runs in GitHub Actions, custom agents? | https://docs.github.com/en/copilot/concepts/agents/coding-agent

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
plus l6_test; first paragraph: what it is, who runs it, what it is NOT; "Where it sits"; "L6 test"; a Capabilities
table of 5-9 rows (capability | detail | evidence | source URL + 2026-12-08) that ALSO covers these comparison
fields where known: what you deploy (code container / framework object / declarative config), frameworks accepted,
session isolation and max session length, memory, identity/auth, tool gateway / MCP, observability, A2A, pricing
unit (from the pricing page only), regions; "Limits and gotchas"; "Run it locally?"; "Sources" (3-6 URLs, primary
first). Maturity carries a date and source. Check the CURRENT name and status as of December 2026; if renamed, give
old and new name with a dated source and keep the slug. If you cannot confirm a product from a primary source,
write a short stub saying so.

## Links
Wikilinks only as [[ai-stack/products/<slug>|Name]] or [[ai-stack/layers/<layer-slug>|Lx Name]].
Layer slugs: l1-application, l3-orchestration-framework, l4-protocols, l5-tools-services, l6-managed-agent-platform,
l7-model-api-gateway.
Product slugs you may link: your own items (optional ones only if you wrote them); bedrock-agentcore,
gemini-enterprise-agent-runtime, azure-ai-foundry-agent-service, langgraph-platform, letta-cloud, crewai-amp (L6
neighbours); anthropic-api, openai-api, mistral-api, gemini-api (L7); claude-agent-sdk, openai-agents-sdk,
google-adk (L3); mcp, function-calling, openai-compatible-api (L4); e2b (L5); claude-code, openai-codex, chatgpt,
github-copilot, claude-apps (L1); claude-models, gpt-models, mistral-models (L9). Everything else: plain text.

## Work
Work in list order. Write each page as soon as you have enough, then go on. Budget is tight (cap $3.5): at most ~6
fetches per product. Finish with reports/area-platforms-s2.md (pages written, the L6 verdict table "product | T1 |
T2 | T3 | verdict", sources that failed, gaps). Your final reply: the report text.
