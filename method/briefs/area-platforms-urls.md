# URL-checker brief: area-platforms-urls

You are a URL checker for the AI Stack wiki. Working dir: <workdir>. Do the work yourself;
never start agents and never use the Task tool. One plain command per Bash call (no `;`, `&&`, pipes, `2>&1`).
You must NOT edit any wiki page. You write exactly one file: reports/area-platforms-urls.md.

## Files to check (all in wiki/ai-stack/products/)
agentforce.md alibaba-cloud-agentrun.md azure-ai-foundry-agent-service.md bedrock-agentcore.md bedrock-agents.md
claude-managed-agents.md cloudflare-agents.md copilot-studio.md crewai-amp.md databricks-agent-bricks.md
digitalocean-managed-agents.md gemini-enterprise.md gemini-enterprise-agent-runtime.md
github-copilot-coding-agent.md google-jules.md inngest.md langgraph-platform.md letta-cloud.md
mistral-agents-api.md oci-generative-ai-agents.md openai-agentkit.md openai-agents-api.md
openai-assistants-api.md openai-responses-api.md relevance-ai.md restate.md servicenow-ai-agents.md
snowflake-cortex-agents.md temporal.md trigger-dev.md watsonx-orchestrate.md
Also: wiki/ai-stack/compare/managed-agent-platforms.md and wiki/ai-stack/compare/hyperscaler-agent-runtimes.md
(if they exist).

## Method
Run ONE python3 command that, for every file above, extracts every URL with the regex `https?://[^\s|)<>\]"'`,;]+`
(strip a trailing `.`), de-duplicates them, and checks each with urllib.request: a GET with header
`User-Agent: Mozilla/5.0`, timeout 15 s, redirects followed; record the final HTTP status code (or the exception
name, e.g. timeout / URLError). Use a thread pool of 16 workers. Print, per file, the URLs whose status is not 200.
If a URL returns 403 or 429, retry it once with
`curl -s -o /dev/null -w "%{http_code}" -L --max-time 15 -A "Mozilla/5.0" <url>` (one URL per Bash call; at most
25 such retries).

## Report: reports/area-platforms-urls.md
- Summary line: number of files, unique URLs, count of 200, count of non-200.
- A table `file | URL | code` with every non-200 result, sorted by file.
- Classify each non-200 as: DEAD (404/410, DNS error), UNCHECKED (403/429/401, bot-blocking or login), OTHER
  (5xx, timeout).
Your final reply: the report text. Budget cap $0.8: be brief.
