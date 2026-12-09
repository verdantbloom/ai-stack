# Report: area-frameworks-s1 (L3 vendor agent SDKs), 2026-12-08

## Pages written (wiki/ai-stack/products/)
openai-agents-sdk, claude-agent-sdk, google-adk, strands-agents, microsoft-agent-framework, semantic-kernel, autogen.

## Key findings
- Claude Agent SDK: renamed from Claude Code SDK (migration guide, v0.1.0 breaking changes). License is Anthropic Commercial Terms; Python repo LICENSE says MIT but README says Commercial Terms govern; TS npm says "SEE LICENSE IN README.md". Rename date not found.
- Google ADK: Python 2.16.0, Java 1.16.0, Go 2.9.0, TS 2.5.0, Kotlin repo exists. Docs moved to adk.dev. Vertex AI Agent Engine now "Agent Runtime on Gemini Enterprise Agent Platform".
- Strands: repos moved to a strands-agents/harness-sdk monorepo (TS repo archived); a "harness" layer added; Rust SDK in preview.
- Microsoft Agent Framework: 1.0 GA 2026-04-03 (devblog title via search only, SECONDARY); Python 1.27.0, .NET 1.29.0; Go preview.
- Semantic Kernel: README banner says it is now Agent Framework; still releasing (Python 1.48.0 on 2026-12-08). Not archived.
- AutoGen: README says ARCHIVED, no fixes (maturity: deprecated). Last PyPI agentchat 0.7.5 (2025-09-30).

## Gaps / UNVERIFIED
- Not read: OpenAI Agents SDK docs on LiteLLM, tracing backend, A2A; JS release date (only the 2026-12-01 monorepo release).
- Claude Agent SDK: rename date, model-provider options (Bedrock/Vertex), tracing, TS release date.
- ADK: Python A2A, non-Gemini providers, Kotlin/Java dates. Strands: AgentCore deploy docs, Python A2A, TS publish date. MAF: A2A, .NET release date, GA devblog page itself. SK: NuGet/Java versions, official support statement. AutoGen: archive date, .NET status.
- Sources that failed: GitHub API hit a rate limit (MAF latest release); adk-docs and some docs returned HTML not read.

## Method note
No WebFetch tool; used curl (byte ranges, Accept: text/markdown) and one WebSearch. Shell file writes need approval, so no temp files.

## Follow-ups
- Read the MAF 1.0 devblog and the SK/MAF devblog for exact support statements.
- Check AG2 as its own page; check Claude Agent SDK changelog for the rename date.
- Verify Bedrock AgentCore deploy docs for Strands and ADK A2A docs.
