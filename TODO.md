# ai-stack wiki TODO (maintainer decisions 2026-12-08)

Done
- Pricing pass deployed 2026-12-08: Pricing section on all 220 products, compare/pricing-* (6), meters-glossary,
  pricing hub. Backup of pre-pass source: pricing/wiki-before-pricing.tgz.
- Deployed: https://wiki.verdantbloom.bar/ai-stack/ (275 pages). L6 provisional-members table added (decision 4).
- Fixed: rates container had DNS alias `wiki`, splitting wiki traffic (was 404ing ~half of requests).

Next
- Round 2 (approved, decision 2), run the week of 2026-12-14 when the plan allowance resets (~$30-40):
  ~25 missing pages (consumer GPUs L16, AMD GPU ISA L15, Slurm/Kata/GPU Operator L13, more L14 providers,
  vendor pages for Cognition, IBM, Alibaba, ClickHouse, Linux Foundation/AAIF), thicken the 8 thin pages
  (grok, genkit, flowise, lancedb, sglang, azure-vms, dspy, haystack), re-verify blocked low-layer pages
  (Intel/Arm/Khronos/JEDEC) through a real browser.
- Monthly refresh of model-family pages (decision 5); fold into the vocabulary research wing's re-harvest.
- Post the drafted comment on cloud-agents #11 once the maintainer approves (drafts/issue-11-comment.md).

Kept
- Slugs keep old names, titles show new ones (decision 3).
