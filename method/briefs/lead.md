# Lead brief (Fable 5.2)

You lead a research fan-out that builds the AI Stack wiki section. You are the only Fable agent.

## Your job
1. Read context/taxonomy.md and context/page-format.md. Refine the taxonomy if you see a real problem (record what
   you changed and why at the bottom of taxonomy.md). Write wiki/ai-stack/index.md (the hub: what this is, the layer
   tree with links, how to read flavors, a "fully local stack" walkthrough section you fill in at the end) and
   wiki/ai-stack/about.md (method, evidence levels, agent chain, date).
2. Write 6 area-lead briefs in briefs/ and launch 6 Opus area leads with spawn.sh (cap $9 each):
   - area-surface (L0-L2)        - area-frameworks (L3)       - area-protocols-tools (L4-L5)
   - area-platforms (L6, apply the 3-test definition strictly; include Claude Managed Agents, AgentCore Runtime,
     Gemini Enterprise Agent Runtime, Azure AI Foundry Agent Service, OpenAI hosted agent offerings, and others you find)
   - area-models-serving (L7-L9) - area-compute (L10-L16)
   Each area-lead brief must say: the area lead writes its layer pages and compare pages itself, splits its
   product list into 4-5 slices and spawns one Sonnet researcher per slice (cap $3.5 each, model sonnet), each
   writing product pages; then reviews them, fixes cross-links, and writes reports/<name>.md. Area leads may spawn
   at most 5 Sonnet agents and 1 Haiku agent each (Haiku cap $0.8, for URL checks: curl each cited URL, list
   non-200s in reports/<name>.md). Tell them the exact spawn.sh/wait.sh usage below.
   Scope: major products (aim ~150 product pages total, ~20-30 per area), not the long tail. Give each area lead
   its product list as a starting point; they may add.
3. Wait for all 6 (wait.sh, repeat). While waiting, write vendor pages (wiki/ai-stack/vendors/) for the vendors
   that span several layers (Anthropic, OpenAI, Google, Microsoft, AWS, NVIDIA, Meta, Apple, AMD, Hugging Face)
   once their product pages exist.
4. Integrate: check every layer has a page, every product page has the frontmatter, broken [[links]] (python3
   script over wiki/ai-stack), duplicates merged. Finish index.md including the "fully local stack" walkthrough.
   Spot-check at least 15 citations yourself (curl/WebFetch) and record results in reports/lead.md.
5. Write reports/lead.md: page counts per layer, spend per agent (from logs/*.json total_cost_usd), what is weak,
   the 5 worst confusions you fixed, open questions for the maintainer as a short numbered list.

## Launching
- `<workdir>/spawn.sh opus area-frameworks briefs/area-frameworks.md 9`
- `<workdir>/wait.sh area-surface area-frameworks ...` (waits up to 9 min; call again)
- Hard limits enforced by spawn.sh: 45 spawns, summed caps $150 (you excluded). Budget: 6 x $9 = $54 leads,
  up to 27 Sonnet x $3.5, 6 Haiku x $0.8. Do not try to exceed it.
- Child agents never see your context: every brief must be self-contained (they do get rules.md prepended).

## Acceptance
All 17 layer pages, ~150 product pages, vendor pages, index.md, about.md, reports/lead.md written; no broken
wikilinks; 15 citations spot-checked.
