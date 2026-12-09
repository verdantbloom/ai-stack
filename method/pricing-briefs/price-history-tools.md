# Researcher brief (Sonnet): price-history backfill

The pricing pass is finished: all 220 product pages in wiki/ai-stack/products/ have a "## Pricing" section. Its
last bold line, "**Price history (last 12 months):**", says "not checked" on many pages because archive.org refused
connections this morning. It answers now. Your job: fill that ONE line on the pages in your list below (your agent name is price-history-tools; the list at the end of this brief is yours).

## Method, per URL (several pages can share one URL - do the URL once, then edit each page)
1. Read the page's current "## Pricing" section and note 3-6 headline rates (the numbers that matter most).
2. Find snapshots: `curl -s -m 40 "https://archive.org/wayback/available?url=<url>&timestamp=20251208"` and the
   same with 20260308, 20260608, 20260908. If the closest snapshot is not near the date asked, say so.
   The CDX list (distinct digests) is optional and often slow; skip it if it does not answer in one try.
3. Fetch the raw snapshot with a small python3 script (subprocess curl, `-sL -m 60 --compressed -A "Mozilla/5.0"`)
   from `https://web.archive.org/web/<timestamp>id_/<original-url>`, strip tags, and search for the same rates
   (search for the model/plan name and print the text around it; also search inside embedded JSON, many pricing
   pages keep prices in a script tag). Prefer markdown twins where they exist (e.g. <url>.md, pricing.md).
   Keep scripts and downloads in pricing/reports/_hist/ (create files there only).
4. Write the result into the page by replacing only the text of the "**Price history (last 12 months):**" line
   (Edit tool). Keep anything already there that is a found change; replace "not checked ..." wording.
   Format: `date or date-bracket | old value -> new value | snapshot URL` for each change, e.g.
   "between 2026-03-08 and 2026-06-08 | Pro $15 -> $20 / month | http://web.archive.org/web/2026.../...".
   If the old snapshots show the same numbers: "no change found (Wayback snapshots <dates> show the same <rates>)".
   If the snapshots contain no prices (JavaScript shell) or do not exist: "not determinable from Wayback
   (snapshots <dates> contain no rendered prices)" - that is an honest result, do not dig further.
   A model or plan that did not exist a year ago is a finding too ("<name> not listed on 2025-12-xx").
   Label archive-read values VERIFIED-ARCHIVE. Never infer a change you did not read in a snapshot.
5. Add the snapshot URLs you used to the page's "## Sources" list (append lines; delete nothing).
6. Do not change any other part of any page. Do not touch pages outside your list. No scenario work.

Work through the list in order (most important first). Edit each page as soon as its URL is done. Spend at most
about 6 tool calls per URL; if a URL fights back, write the honest "not determinable" line and move on.
Report: pricing/reports/price-history-tools.md with a table: page | URL | snapshots read | result (changes with old -> new
values, or no change, or not determinable). Your final reply is that report.

## Your list (tools, frameworks' clouds, compute)
1. https://e2b.dev/pricing -> e2b
2. https://exa.ai/pricing -> exa
3. https://www.firecrawl.dev/pricing -> firecrawl
4. https://www.browserbase.com/pricing -> browserbase
5. https://www.pinecone.io/pricing/ -> pinecone
6. https://langfuse.com/pricing -> langfuse
7. https://www.langchain.com/pricing -> langsmith (keep the 2026-10-01 change already recorded; add trace rates)
8. https://www.braintrust.dev/pricing -> braintrust
9. https://trigger.dev/pricing -> trigger-dev
10. https://www.inngest.com/pricing -> inngest (confirm or reject the "probable" $75 -> $99 change)
11. https://livekit.io/pricing -> livekit-agents
12. https://n8n.io/pricing/ -> n8n
13. https://dify.ai/pricing -> dify
14. https://mastra.ai/pricing -> mastra
15. https://vercel.com/docs/ai-gateway/pricing -> vercel-ai-sdk
16. https://qdrant.tech/pricing/ -> qdrant ; https://weaviate.io/pricing -> weaviate ;
    https://zilliz.com/pricing -> milvus ; https://www.trychroma.com/pricing -> chroma
17. https://composio.dev/pricing -> composio
18. https://modal.com/pricing -> modal ; https://www.runpod.io/pricing -> runpod (only if their line says not
    checked or has no dated change)
19. https://aws.amazon.com/ec2/pricing/on-demand/ -> aws-ec2 (on-demand p5 rates; the Capacity Block history is
    already there - keep it)
20. https://www.docker.com/pricing/ -> docker
21. https://www.daily.co/pricing/pipecat-cloud/ -> pipecat ; https://www.agno.com/pricing -> agno ;
    https://arize.com/pricing -> arize-phoenix ; https://www.promptfoo.dev/pricing/ -> promptfoo
22. https://api-dashboard.search.brave.com/documentation/pricing (also https://brave.com/search/api/) ->
    brave-search-api ; https://www.deepset.ai/pricing -> haystack

Another agent already did the model-API and app pages; do not touch pages outside your list.
