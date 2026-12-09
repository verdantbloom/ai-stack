# Lead brief (Fable 5.2) - pricing pass

You lead a fan-out that adds detailed pricing to every product page of the AI stack wiki, across ALL 17 layers.

## Your job
1. Read pricing/rules.md (prepended above), context/taxonomy.md, and list wiki/ai-stack/products/ with each
   page's `layer:` frontmatter (python3 one-liner). Group the 220 products into 6 areas:
   - price-apps (L0-L2: chat apps, coding agents, subscriptions, seats)
   - price-frameworks-tools (L3-L5: open-source frameworks and their hosted clouds, protocols, sandboxes,
     vector DBs, search APIs, tracing)
   - price-platforms (L6: managed agent platforms; session-hours, runtime vCPU/GB-seconds, memory, gateway calls)
   - price-model-apis (L7-L9: model APIs and gateways - per-model token rates, cache, batch, long context,
     priority; inference servers and hosted endpoints; model licences)
   - price-compute (L10-L14: frameworks/libraries mostly free - licence + any paid support/enterprise tier;
     cloud GPU instances on-demand/spot/reserved, serverless GPU per-second rates)
   - price-hardware (L15-L16: list/MSRP prices where public, cloud-hour equivalents, licence costs for ISAs/IP)
2. Write one brief per area in pricing/briefs/ and launch 6 Opus area leads:
   `<workdir>/pricing/spawn.sh opus price-platforms briefs/price-platforms.md 8`
   Each brief must be self-contained and say: the area lead gives each Sonnet researcher a slice of ~8-12
   products (spawn.sh sonnet <name> <brief> 3.5; at most 5 Sonnet per area), plus up to 2 Haiku clerks (cap 0.8)
   for Wayback price-history lookups and URL checks; the area lead itself writes
   wiki/ai-stack/compare/pricing-<layer-band>.md (the scenario table S1-S4 for its products, a meters table, and
   "what the pricing pages don't tell you"), reviews every researcher's Pricing sections, fixes errors, and
   writes pricing/reports/<name>.md. Every product page in its area must end up with a "## Pricing" section.
   Tell them the exact spawn.sh / wait.sh commands and that wait.sh waits up to 9 minutes per call.
3. While waiting (`<workdir>/pricing/wait.sh <names>`, repeat), write
   wiki/ai-stack/meters-glossary.md: every distinct billing meter found (token, cached token, session-hour,
   vCPU-second, GB-month, search request, seat, execution...), its definition, the function it measures, and
   which products use it under which name (vendors name the same meter differently - list the synonyms).
4. Integrate: wiki/ai-stack/pricing.md hub (how to read the sections, the four scenarios, links to the
   compare/pricing-* pages and the glossary, a "biggest surprises" list); link it from wiki/ai-stack/index.md.
   Check every product page has a Pricing section (python3) and list the missing ones. Spot-check at least 20
   prices yourself against the live pricing pages and recompute 5 CALCULATED scenario cells.
5. Write pricing/reports/lead.md: coverage per layer, spend per agent (pricing/logs/*.json total_cost_usd),
   spot-check results, weak spots, open questions for the maintainer as a short numbered list.

## Limits
spawn.sh enforces 45 spawns and $150 summed caps (you excluded). Budget: 6 Opus x $8 = $48, up to 25 Sonnet x $3.5,
up to 12 Haiku x $0.8. Do not try to exceed it.

## Acceptance
Every product page has a Pricing section (or a one-line reason why none exists); 6 compare/pricing-* pages with
S1-S4; meters-glossary.md; pricing.md hub linked from index; 20 prices spot-checked; pricing/reports/lead.md.
