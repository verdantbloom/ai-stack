# price-apps report: pricing pass, L0-L2 (chat apps, coding agents, subscriptions, seats)

Area lead: price-apps (Opus). Date: 2026-12-08. Status: **acceptance met.**
- All 38 product pages have a "## Pricing" section in the shared format. A python3 check confirmed, for every page:
  "## Pricing" is present, all six bold lines are present, there is a "Checked 2026-12-08" line, the table header is
  present, Pricing comes before Sources, "## Sources" still exists, and every non-empty line of the pre-pass page
  (from pricing/wiki-before-pricing.tgz, read in memory, not unpacked) is still present. Pages grew, and none shrank.
- wiki/ai-stack/compare/pricing-l0-l2.md is written. It has: an L0 paragraph; a METERS table (38 rows); a SCENARIO
  table S1-S4 with a Workings section; 15 fine-print items with quotes; and links to [[ai-stack/pricing]] and
  [[ai-stack/meters-glossary]]. Those two pages don't exist yet; the lead writes them. All other wikilinks resolve.

## Headline finding
Vendors in this band sell seats but meter allowances (5-hour and weekly windows, credit pools, tasks a day, fair
use), and none of them publish the allowance in tokens. Above the allowance, every product falls back to tokens at
API rates. At the reference rate (Claude Sonnet 5.5: $2 in / $0.10 cache read / $10 out per 1M tokens, which is
also GPT-6.2 Sol's rate), the always-on agent (S3) costs **$1,200/month** on every product that can run it. The
10-seat team plus that agent (S4) comes to **$1,260-$1,620** for most coding products. The outliers are Copilot
Studio (S3 $4,896) and Relevance AI (S4 $10,579, driven by $0.08 per tool-run Action).

## Coverage
| product | has Pricing section | evidence quality | pricing URL |
|---|---|---|---|
| chatgpt | yes | VERIFIED via help.openai.com + Codex page (chatgpt.com/pricing uses JS placeholders); Business Premium seat UNVERIFIED | https://chatgpt.com/pricing |
| openai-codex | yes | VERIFIED seats + credit table; credit USD price UNVERIFIED | https://developers.openai.com/codex/pricing (now redirects to learn.chatgpt.com/docs/pricing) |
| openai-agentkit | yes | VERIFIED | https://developers.openai.com/api/docs/pricing |
| custom-gpts-and-gems | yes | VERIFIED (GPT gate); Gems gate UNVERIFIED | help.openai.com creating-a-gpt; https://gemini.google/subscriptions/ |
| github-copilot | yes | VERIFIED; per-model credit rates added by the lead | https://github.com/features/copilot/plans |
| github-copilot-coding-agent | yes | VERIFIED; Actions runner rate added by the lead; default runner size UNVERIFIED | docs.github.com cloud-agent + actions-runner-pricing |
| microsoft-365-copilot | yes | VERIFIED Business $18 annual; monthly and Enterprise prices UNVERIFIED (Microsoft returns 403 to curl) | https://www.microsoft.com/en-us/microsoft-365-copilot/pricing |
| copilot-studio | yes | VERIFIED packs + rate card; PAYG rate UNVERIFIED | microsoft.com Copilot Studio + Learn billing-rates |
| agents-md | yes | VERIFIED (MIT) | https://agents.md |
| claude-apps | yes | VERIFIED (re-checked by the lead) | https://claude.com/pricing |
| claude-code | yes | VERIFIED | https://claude.com/pricing + code.claude.com/docs/en/costs |
| gemini-app | yes | VERIFIED (re-checked by the lead) | https://gemini.google/subscriptions/ |
| gemini-cli | yes | VERIFIED limits; Code Assist seat price UNVERIFIED | repo quota doc + README |
| gemini-enterprise | yes | PARTIAL: "starting at" $30 / $14 only; pricing URL serves a 404 page | https://cloud.google.com/gemini-enterprise/pricing |
| google-jules | yes | VERIFIED | https://jules.google/docs/usage-limits/ |
| apple-intelligence | yes | VERIFIED statements (no price page) | apple.com/apple-intelligence |
| claude-code-plugins | yes | VERIFIED (format) | code.claude.com docs |
| claude-md-and-rules-files | yes | VERIFIED (format) | code.claude.com docs |
| agent-skills | yes | VERIFIED (format) | https://agentskills.io/specification |
| cursor | yes | VERIFIED (now Grok Build; cursor.com/pricing 308 -> grok.com/pricing); annual prices UNVERIFIED | https://grok.com/pricing |
| grok | yes | VERIFIED plans; Grok Business UNVERIFIED | https://grok.com/pricing |
| windsurf | yes | VERIFIED (windsurf.com/pricing -> devin.ai/pricing) | https://devin.ai/pricing |
| devin | yes | VERIFIED (Teams $80 flat re-checked by the lead); ACU price contact sales | https://devin.ai/pricing |
| perplexity | yes | VERIFIED annual Pro/Max ($17/$167, re-checked by the lead); monthly prices UNVERIFIED | https://www.perplexity.ai/hub/pricing |
| le-chat | yes | VERIFIED; "$50 /mo Users" unexplained | https://mistral.ai/pricing |
| relevance-ai | yes | VERIFIED | https://relevanceai.com/docs/get-started/pricing |
| servicenow-ai-agents | yes | SECONDARY only (contact sales; vendor page 403) | servicenow.com (no public price) |
| aider | yes | VERIFIED licence | https://aider.chat |
| anythingllm | yes | VERIFIED | https://anythingllm.com/cloud |
| cline | yes | VERIFIED + VERIFIED-ARCHIVE | https://cline.bot/pricing |
| goose | yes | VERIFIED licence | https://github.com/block/goose |
| hermes-agent | yes | VERIFIED plans; Portal per-token rates UNVERIFIED | https://hermes-agent.nousresearch.com |
| jan | yes | VERIFIED licence | https://jan.ai |
| librechat | yes | VERIFIED licence | https://librechat.ai |
| lm-studio | yes | VERIFIED plans; credit rate UNVERIFIED | https://lmstudio.ai/pricing |
| open-webui | yes | VERIFIED licence text; enterprise contact sales | https://docs.openwebui.com/enterprise |
| openclaw | yes | VERIFIED licence | GitHub repo |
| opencode | yes | VERIFIED (re-checked by the lead) + VERIFIED-ARCHIVE | https://opencode.ai/go , /docs/zen/ |

## METERS LIST (for the glossary)
| meter | vendor's name for it | products |
|---|---|---|
| seat-month (individual) | Plus / Pro / Max / Ultra / Go / AI Pro / Premium / Super / Bionic+ | chatgpt, openai-codex, claude-apps, claude-code, gemini-app, github-copilot, cursor, grok, windsurf, devin, perplexity, le-chat, hermes-agent, lm-studio, opencode (Go) |
| seat-month (team) with minimum | Business seat (min 2), Team Standard/Premium seat (2-150), Enterprise seat (20 min), granted seat | chatgpt, claude-apps, github-copilot, microsoft-365-copilot, gemini-enterprise, perplexity, le-chat, opencode Go Teams |
| flat team fee credited to a pool | Teams ($80 flat, up to 100 members) | windsurf, devin |
| per-organization plan | Team ($234/$349) | relevance-ai |
| per-instance month | Cloud Basic / Pro | anythingllm |
| rolling usage window | 5-hour limit, weekly limit, monthly limit | claude-apps, claude-code, chatgpt/codex, opencode Go |
| weekly usage pool (multiple of base) | weekly pool ("4x/15x/50x Plus") | cursor, grok |
| credit = $0.01 converted from tokens | GitHub AI Credits | github-copilot, github-copilot-coding-agent |
| credit per 1M tokens | Credits | openai-codex, chatgpt |
| overage tokens at API rate | usage credits / extra usage / on-demand credits / third-party usage | claude-apps, claude-code, devin, windsurf, cursor, le-chat (PAYG) |
| per-token surcharge | Grok Build Token Rate ($0.25/1M) | cursor |
| per-response / per-1k-token platform credit | Copilot Credit | copilot-studio (and M365 Copilot agents) |
| tool run | Action ($80 per 1,000) | relevance-ai |
| pass-through LLM/tool cost | Vendor Credit ($20 per 10,000) | relevance-ai |
| per tool call | web search / file search tool call | openai-agentkit |
| GB-day storage | ChatKit / file-search storage | openai-agentkit |
| container session | 20-minute container session, 5-min minimum | openai-agentkit |
| runner minute (rounded up per job) | GitHub Actions minutes | github-copilot-coding-agent |
| agent compute unit | ACU (Enterprise only now) | devin, windsurf |
| tasks per rolling 24h + concurrency | Daily Tasks, Concurrent Tasks | google-jules |
| model requests per user per day | maximum model requests / user / day | gemini-cli |
| search / research / agent limits per week or month | Pro Search, Research, Comet limits; Computer credits | perplexity |
| assist | Now Assist assist / assist pack | servicenow-ai-agents |
| end users per rolling 30 days (licence) | branding threshold (50) | open-webui |
| card fee per top-up | 4.6% + $0.31 | opencode Zen |
| context tokens per request (formats) | skill metadata (~100 tokens), CLAUDE.md, plugin descriptions | agent-skills, claude-md-and-rules-files, claude-code-plugins, agents-md, custom-gpts-and-gems |

## Review: checks done and errors fixed
Rates re-checked against live pages (curl, 2026-12-08), at least 2 per researcher:
- s1: GitHub Copilot Pro $10 / Pro+ $39 / Max $100 and "1 AI credit = $0.01 USD": match. M365 Copilot: Microsoft
  returns 403 to curl, so it could not be re-checked.
- s2: Claude Pro $17/$20, Team Standard $20/$25, Premium $100/$125, Enterprise US$20 + 20-seat minimum: match. Gemini
  AI Plus $4.99, Pro $19.99, Ultra $99.99/$199.99: match.
- s3: Devin/Windsurf Teams "flat $80/month for up to 100 members, with no per-seat price", Pro $20, Max $200: match.
  Perplexity Pro $17 and Max $167 billed annually: match.
- s4: opencode Go $10 and Go Plus $40: match.
Every scenario number on the compare page was recomputed (see its Workings).

Fixes and additions made by the lead:
1. github-copilot: the researcher marked the per-model credit table UNVERIFIED. I read docs.github.com
   models-and-pricing ("All prices are per 1 million tokens"; Sonnet 5.5 $2.00 / $0.10 / $2.50 / $10.00) and replaced
   the UNVERIFIED S1-S4 with CALCULATED figures (S1 20 credits, S4 $1,260).
2. github-copilot: price history now has the verified switch date ("As of June 1, 2026, GitHub replaced request-based
   billing"), the legacy annual-plan downgrade rule, and the clerk's $0.04/premium-request archive quote.
3. github-copilot-coding-agent: added the Actions runner rate ($0.006/min Linux 2-core, rounded up per job) and
   CALCULATED S1 $0.26 and S3 $1,560 (these were UNVERIFIED).
4. devin, windsurf, cursor, perplexity, chatgpt: merged the clerks' Wayback findings into the price-history lines.
   Devin: ACU self-serve ended between 2026-03-22 and 2026-06-08, and the $40/seat Teams fee was dropped after
   2026-09-17. Windsurf: Pro $15 -> $20 between 2026-03-08 and 2026-05-27. Cursor: the Plus/Premium ladder
   appeared after 2026-09-08. Perplexity: enterprise per-seat figures from the 2026-01 snapshot. ChatGPT: Business
   was $24 monthly in Dec 2025 (now $25), date not bracketed.
5. Conflict resolved: clerk h2 saw Devin Teams "$80/month + $40/mo per full dev seat" (Jun-Sep 2026), but s3 said
   flat $80. The live page confirms s3 is current, and the clerk's figure is now recorded as history.
6. Checked, no change needed: s1's Copilot Studio S2 counts only 600k billable tokens. That is correct, because the
   page quotes prompt-cache reads as "No" (not billed). Also: the ChatGPT page's credit expiry (12 months, 180 days
   in Japan) is consistent.
7. Compare page: replaced four paraphrases that had been written in quotation marks with exact quotes, or removed the
   quotation marks.

## UNVERIFIED items (open)
- ChatGPT Business Premium seat price; numeric 5-hour/weekly allowances for every OpenAI/Anthropic plan; Codex credit
  USD price.
- Claude: expiry of monthly API credits; ZDR; whether S4 volumes fit a Team Standard seat; the conditions on Team's
  "up to $500" pooled API credits.
- GitHub: Free/Student credit sizes; included Actions minutes; the coding agent's default runner size.
- Microsoft: M365 Copilot monthly-billing and Enterprise prices; Copilot Studio PAYG per-credit rate (pages 403).
- Google: Gemini Enterprise per-edition prices (the pricing URL serves a 404 page); Gemini AI credit price; Code
  Assist seat prices; which Ultra tier includes Jules; Gems creation gate.
- Cursor/Grok: annual prices, weekly pool size, Bugbot price, Cloud Agent VM charge. Devin: quota sizes, ACU price,
  model rate table. Perplexity: monthly prices, Computer credit value. Le Chat: "$50 /mo Users", PAYG rate.
  Relevance AI: credits per token. ServiceNow: everything (SECONDARY only).
- Hermes Portal rates, LM Studio credit rate and org seat price, Cline provider rates / ClinePass, opencode credit
  expiry and the Zen-page vs docs Sonnet 5.5 cache-read conflict ($0.10 vs $0.20).
- Price history "not checked": gemini-enterprise, grok, jan, librechat, openclaw, open-webui, lm-studio (archive fetch
  failed), apple-intelligence; Microsoft pages (Wayback only has 2025-08 captures).

## Agents and cost
| agent | model | cap | cost | result |
|---|---|---|---|---|
| price-apps-s1 (OpenAI + Microsoft/GitHub, 9 pages) | Sonnet | $3.50 | $1.54 | 9/9 pages |
| price-apps-s2 (Anthropic + Google + Apple, 10 pages) | Sonnet | $3.50 | $1.23 | 10/10 pages |
| price-apps-s3 (commercial coding/chat, 8 pages) | Sonnet | $3.50 | $1.41 | 8/8 pages |
| price-apps-s4 (open-source/local, 11 pages) | Sonnet | $3.50 | $0.95 | 11/11 pages |
| price-apps-h1 (Wayback, 12 URLs) | Haiku | $0.80 | $0.20 | partial (5 URLs compared; Microsoft 403; CDX rate-limited) |
| price-apps-h2 (Wayback, 13 URLs) | Haiku | $0.80 | $0.19 | 13/13 URLs |
| lead (price-apps) | Opus | $8.00 | about $3.5 at the time of writing | review, compare page, report |
Total area spend: about $9.0 (agents $5.52 + lead).

The clerks finished after the researchers, so the researchers ran their own single Wayback check, and the lead
merged the clerks' results afterwards.

## Follow-ups
- A browser-capable fetch for Microsoft (M365 Copilot, Copilot Studio PAYG), perplexity.ai/hub/pricing (monthly
  toggle, Enterprise tab) and grok.com/pricing (annual toggle). curl gets 403 or JS shells on these.
- The real Gemini Enterprise price sheet (Cloud SKU page) and the Code Assist seat prices.
- Read help.openai.com "ChatGPT rate card (Business credit-based)" for the Codex credit USD price, which would turn
  the Codex S1-S3 figures from USD-API-equivalent into credit cost.
- Read docs.devin.ai/desktop/models.md for the Devin/Windsurf per-model rates, to replace the reference rate in their
  scenarios.
- Intermediate Wayback snapshots (2026-03/06/09) for claude.com/pricing and gemini.google/subscriptions, to date the
  Team-seat and Ultra changes.
- Antigravity CLI (the successor to the Gemini CLI free tier) has no page; candidate for a new L1 page.
- Glossary suggestion: define "allowance" (window or pool, unpublished in tokens) separately from "credit"
  (a priced unit), because this band mixes the two constantly.
