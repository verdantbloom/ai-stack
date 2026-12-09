# Method

How this was made, kept for reproducibility.

- `../context/`: the taxonomy (layers, flavor tags, the L6 three-test definition), the page format, and the shared
  rules every agent got (`rules.md` for the map, `pricing-rules.md` for the pricing pass).
- `briefs/`: the prompts for the first run (one Fable lead, 6 Opus area leads, 26 Sonnet researchers, URL checkers).
  About 30 minutes, $52.82.
- `pricing-briefs/`: the prompts for the pricing pass (same chain, 42 agents). $65.64.
- `reports/`, `pricing-reports/`: each agent's own report: pages written, sources checked, what it could not
  verify, follow-ups. `lead.md` in each is the integration report with spot-checks.
- `../scripts/spawn.sh`, `wait.sh`: the launcher each level used (detached `claude -p` per agent, hard spawn and
  spend ceilings). `<workdir>` marks the original working directory.
- `../scripts/to_markdown.py`: converted the original `[[wikilinks]]` into plain markdown links for GitHub.

Downloaded vendor pages and run logs are not included (third-party content and local session data).
