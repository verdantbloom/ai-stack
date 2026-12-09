# Report: area-platforms-s3

Pages written (wiki/ai-stack/products/): langgraph-platform, cloudflare-agents, letta-cloud, crewai-amp, temporal, inngest, trigger-dev, restate (all 8 items, incl. optional).

## L6 verdict table
| product | T1 | T2 | T3 | verdict |
|---|---|---|---|---|
| langgraph-platform (LangSmith Deployment) | met | met | met | L6 |
| cloudflare-agents | unresolved (leans not met) | not met | met | boundary: L3 + L5 (frontmatter layer L3) |
| letta-cloud | met | met | met | L6 |
| crewai-amp | met | met | met | L6 |
| temporal | not met | not met | unresolved | boundary L5 |
| inngest | not met | not met | met (generic) | boundary L5 |
| trigger-dev | unresolved | unresolved | met | boundary L5 (closest to L6; unresolved) |
| restate | not met | not met | unresolved | boundary L5 |

## Key facts to carry
- LangGraph Platform renamed LangSmith Deployment, October 2025 (SECONDARY; exact day not found; the blog URL I guessed returned 404). Current docs call the runtime "LangSmith Agent Server". Pricing since 2026-10-01 is usage-based (LSU per vCPU/GiB-hour), replacing per-run and uptime pricing.
- CrewAI Enterprise renamed AMP, reported October 2025 (SECONDARY only). Pricing page lists only Basic (50 executions/month) and custom Enterprise.
- Letta docs pivoted to the "Letta Code" harness, Agent SDK and a self-hosted App Server; the slug `letta` (L3) should reflect that old MemGPT-era server docs are stale.
- Cloudflare Agents: each agent is a Durable Object; billed as Workers/DO; no agent-resource API found.

## Sources that failed
- https://www.langchain.com/blog/langgraph-platform-is-now-langsmith-deployment (404, guessed URL)
- https://www.langchain.com/blog/langsmith-deployment (404, guessed URL)
- https://www.inngest.com/docs/llms.txt (404)
- https://github.com/cloudflare/agents and https://docs.temporal.io/ home: not fetched (budget), UNVERIFIED.

## Gaps
- Dollar value of one LSU not read. Regions unknown for most products. A2A endpoint content for LangSmith/CrewAI read only as page titles. CrewAI "Factory" on-prem name not found. Restate and Inngest paid-tier prices and Inngest AgentKit not read. Cloudflare Agents licence and Temporal/Restate licence strings not read from repos. Trigger.dev machine size price table labels not captured.
- Fetching used curl plus an HTML-to-text helper in /tmp (not the web-fetch agent); page text comes from vendor-rendered HTML, so JS-only content could be missing.

## Follow-ups
- Re-check the Cloudflare Agents L6 call once the docs show an agent-management API; fetch the repo for licence.
- Confirm rename dates from primary changelog entries (LangChain, CrewAI).
- Read Inngest AgentKit and Restate Harness as L3 pages.
- Check that `letta`, `crewai`, `langgraph`, `mcp`, `a2a`, `langsmith`, `e2b`, `pydantic-ai`, `langchain`, `vercel-ai-sdk`, `mastra` pages exist; several wikilinks point to slugs written by other researchers (only crewai, openai-agents-sdk existed when I started).
