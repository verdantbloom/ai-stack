# URL checker brief: area-frameworks-urls

Rules: working dir <workdir>. Do the work yourself; never start agents, never use the Task tool.
One plain command per Bash call (no `;`, `&&`, pipes, `2>&1`). Write ONLY the file reports/area-frameworks-urls.md.
Do NOT edit any wiki page. Budget cap $0.8: be efficient.

Task: check every http(s) URL cited in these files and report the ones that do not return HTTP 200.

Files (all under wiki/ai-stack/):
products/openai-agents-sdk.md, products/claude-agent-sdk.md, products/google-adk.md, products/strands-agents.md,
products/microsoft-agent-framework.md, products/semantic-kernel.md, products/autogen.md, products/langgraph.md,
products/langchain.md, products/llamaindex.md, products/haystack.md, products/dspy.md, products/llama-stack.md,
products/crewai.md, products/agno.md, products/pydantic-ai.md, products/mastra.md, products/vercel-ai-sdk.md,
products/smolagents.md, products/letta.md, products/livekit-agents.md, products/pipecat.md, products/n8n.md,
products/dify.md, products/langflow.md, products/flowise.md, products/genkit.md,
compare/agent-sdks.md, compare/low-code-agent-builders.md, compare/voice-agent-frameworks.md

Method (recommended, one Bash call): write nothing to disk except the report; run ONE python3 command with `-c` that
- reads each file above, extracts URLs with the regex `https?://[^\s|)>\]` + "`" + `,]+` and strips trailing `.`/`;`,
- de-duplicates them,
- requests each with urllib (method GET, header User-Agent "Mozilla/5.0", timeout 15 s, follow redirects),
  catching HTTPError (record the code) and other errors (record "ERR <type>"),
- prints lines `file | url | code` for every result that is not 200.
If the python one-liner is impractical, use `curl -s -o /dev/null -w "%{http_code}" -L --max-time 15 -A "Mozilla/5.0" <url>`,
one URL per Bash call.
Some URLs are API endpoints (api.github.com, registry.npmjs.org, pypi.org/pypi/.../json): they count too. A GitHub API
403/429 means rate-limited: list it as "unchecked (rate limit)", not dead. A 403 from a bot-blocking site is "unchecked".

Write reports/area-frameworks-urls.md with: number of unique URLs checked; a table `file | url | code | verdict`
(verdict = dead (404/410/DNS error), unchecked (403/429/timeouts), other) for every non-200 URL; nothing else needed.
Your final reply is that report text.
