# Report: area-models-serving-s1

## Pages written (wiki/ai-stack/products/)
anthropic-api, openai-api, gemini-api, mistral-api, vertex-ai, amazon-bedrock, azure-ai-foundry-models, hf-inference-providers.

## Renames found (as of 2026-12-08)
- Vertex AI -> "Gemini Enterprise Agent Platform" -> "Gemini platform" (docs.cloud.google.com/gemini/platform/name-changes). Slug kept.
- Azure AI Foundry -> "Microsoft Foundry"; docs path /azure/ai-foundry/ redirects to /azure/foundry/. Azure OpenAI is now "Azure OpenAI in Microsoft Foundry models".
- Anthropic docs: "Claude Platform Docs" / "Claude API"; docs.claude.com still serves.
- Mistral: docs home is now Vibe / Studio / Inference; also hosts third-party models (GLM, DeepSeek).
- HF Inference Providers: docs say routing is powered by OpenRouter (relevant to the openrouter page).
- Gemini API docs: new Interactions API as the quickstart; sample model "gemini-4-carbon".

## Sources that failed
- https://docs.cloud.google.com/gemini/platform/docs/name-changes: 404 (correct URL is /gemini/platform/name-changes, which worked).
- Fetched via curl (no WebFetch available); no failed primary source otherwise.

## Gaps (marked unknown on pages)
- Data residency: Claude API, Gemini API, OpenAI API, HF Inference Providers.
- Vertex AI: API shape, OpenAI-compat, batch, caching not read.
- Azure Foundry Models: API shape (v1/Responses), caching, hosted tools not read.
- OpenAI: Agents API/"Agents" section in docs and Assistants deprecation status not verified; migrate table cells empty in markdown.
- Mistral: batch and caching only from index descriptions; hosted tools not covered.
- Gemini: Decisions API / managed agents not read.
- Model names in docs (GPT-6.x, gemini-4-carbon, Claude 5.x) come straight from vendor pages; no second source.

## Follow-ups
- Cross-check the OpenRouter-powers-HF claim and add to openrouter page.
- Read Vertex/Foundry API-shape pages (OpenAI compat, caching) to fill unknowns.
- Check Claude Platform on AWS vs Bedrock distinction for amazon-bedrock page.
