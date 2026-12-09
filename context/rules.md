# Shared rules (every agent)

Project: the AI STACK WIKI, a new section of https://wiki.verdantbloom.bar at /ai-stack/. It maps the whole AI
stack, from the end user down to assembly and silicon, as a tree of LAYERS, with every product placed on exactly
the layer(s) it occupies and tagged with FLAVORS. Working dir: <workdir>. Today is 2026-12-08.
Taxonomy (read it first): context/taxonomy.md. Page format: context/page-format.md.

- Do the work yourself. Only agents whose brief says so may start agents, and only via spawn.sh. Never use the
  Task tool or background agents.
- One plain command per Bash call (no `;`, `&&`, pipes or `2>&1`). For a long wait, set the Bash timeout to 600000.
- Write only inside wiki/ai-stack/ and reports/. Use paths relative to the working dir.
- Sources: primary first (vendor docs, GitHub repos/READMEs, specs, papers, datasheets). Every claim gets a source
  URL and the access date. Mark claims VERIFIED (you read it in a primary source), SECONDARY (news/blog), or
  MARKETING (vendor claim with no technical doc behind it). A failed/404 source = UNVERIFIED, never "not supported".
- Never invent a product, feature, version or date. A gap is fine; write "unknown".
- Compare things only within one layer. A vendor is never a peer of a product; it is a group of products.
- No secrets, no private personal details. Public information only.
- Write pages EARLY and extend them. Before writing a product page, check whether it exists (ls / Read) and
  extend instead of duplicating; file names are kebab-case product names (e.g. products/vllm.md).
- Stop when your brief's acceptance is met. Put ideas under "Follow-ups" in your report.
- Your report: reports/<your-name>.md (pages written, sources checked, gaps, follow-ups). If a Write is refused,
  put the full report in your final reply. Your final reply: the report text.
