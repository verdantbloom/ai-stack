# price-apps-s1 report (2026-12-08)
All 9 pages got a "## Pricing" section (inserted before "## Sources"; sources added). No price-apps-h1/h2 reports existed, so Wayback was checked only for Codex (CDX: ~70 distinct digests 2025-12 to 2026-12, contents not compared) - elsewhere "not checked". Wayback availability/CDX calls failed (network exit 7) for openai.com/api/pricing and chatgpt.com/pricing.

## Per product
| product | pricing URL | evidence quality |
|---|---|---|
| chatgpt | chatgpt.com/pricing (client-rendered, prices are template placeholders) | Prices from help.openai.com (Plus $20, Pro 100/200/500) and Codex page (Go $8, Business $20 annual / $25 monthly, min 2 users). Business "Premium seat" price UNVERIFIED. Numeric usage quotas not published. |
| openai-codex | developers.openai.com/codex/pricing | Good: seats, credit-per-1M-token table, USD token rates, voice. Plan allowances and credit USD price UNVERIFIED. |
| openai-agentkit | developers.openai.com/api/docs/pricing(.md) | Good. Agent Builder shut down 2026-11-30 (ChatKit remains). |
| custom-gpts-and-gems | help.openai.com creating-a-gpt; gemini.google/subscriptions | GPT creation now unavailable on personal plans; ended for Enterprise 2026-10-26. Gems plan gate UNVERIFIED. |
| github-copilot | github.com/features/copilot/plans, docs.github.com plans | Good. Metering is now GitHub AI Credits (1 credit = $0.01), not premium requests. Per-model credit rates UNVERIFIED. |
| github-copilot-coding-agent | same + docs cloud-agent page | Credits + separate monthly Actions/cloud compute allowance (size/rate UNVERIFIED); 59-minute session cap. |
| microsoft-365-copilot | microsoft.com/en-us/microsoft-365-copilot/pricing (old URL 403) | Copilot Business $18 (was $21) paid yearly; bundles $23.50 / $32.00. Enterprise price and exact monthly-billing amounts UNVERIFIED. |
| copilot-studio | microsoft.com copilot-studio page + Learn billing-rates | Pack $200 per 25,000 credits; several row labels lost in extraction; PAYG per-credit rate UNVERIFIED. |
| agents-md | agents.md | Free, MIT (OpenAI, 2025). |

## Scenarios (all CALCULATED; formulas on the pages)
- Codex (GPT-6.2 Sol, uncached): S1 = 60k x 50/1M + 8k x 250/1M = 3 + 2 = 5 credits ($0.20 at USD API rate: 60k x $2/1M + 8k x $10/1M). S2 = 0.5 x 50 + 0.5 x 2.5 + 0.1 x 250 = 25 + 1.25 + 25 = 51.25 credits (not a RAG product; indicative). S3 = 6,000 x 5 = 30,000 credits = $1,200 at USD rate (credit USD price UNVERIFIED). S4 = Business 10 x $20 = $200/mo annual ($2,400/yr), 10 x $25 = $250/mo monthly; fit to allowance UNVERIFIED.
- ChatGPT: S1-S3 n/a (needs Codex/API billing); S4 as Codex Business seats above.
- GitHub Copilot: S4 Business 10 x $19 = $190/mo = 19,000 pooled credits ($190 of usage at $0.01); Enterprise 10 x $39 = $390/mo. S1-S3 credits per session UNVERIFIED. Coding agent S3 = 6,000 x 10 min = 1,000 compute hours (> 720 h wall clock, needs concurrency) - allowance would be exceeded; n/a as a plan feature.
- M365 Copilot: S4 10 x $18 = $180/mo ($2,160/yr). S1-S3 n/a.
- Copilot Studio (pack price $200/25,000 = $0.008/credit; "standard" tool rate 1.5 credits/1k tokens): S1 = 68 x 1.5 = 102 credits = $0.82; S2 = 600 x 1.5 = 900 credits = $7.20; S3 = 6,000 x 102 = 612,000 credits = $4,896. These assume the whole token flow runs through a standard prompt tool, an assumption.
- AgentKit (tools only): S1 20 web searches = $0.20 (20 x $10/1k); S3 120,000 calls = $1,200 web search or $300 file search.
- custom-gpts-and-gems, agents-md: n/a.

## Meters list
| meter | vendor's name | product |
|---|---|---|
| seat-month | Go/Plus/Pro/Business seat | ChatGPT, Codex |
| credit per 1M tokens | Credits (Codex) | Codex |
| USD per 1M tokens | usage-based billing | Codex Enterprise |
| voice minute | Voice in Desktop ($0.05/min; 1.25 credits/min) | Codex |
| AI credit ($0.01) | GitHub AI Credits | Copilot, coding agent |
| Actions/cloud compute allowance | monthly GitHub account allowance | coding agent |
| seat-month | Copilot Business $19 / Enterprise $39 | Copilot |
| seat-month | M365 Copilot Business $18 | M365 Copilot |
| Copilot Credit | per answer / grounding / 1k tokens / voice minute / agent-flow action | Copilot Studio |
| tool call | web search $10/1k, file search $2.50/1k | AgentKit |
| GB-day | ChatKit upload / file-search storage $0.10 | AgentKit |
| container session | 1 GB $0.03 per 20-minute session, 5-min minimum | AgentKit |

## UNVERIFIED items
ChatGPT Business Premium seat price; usage allowances (5-hour/weekly) of every plan; Codex credit USD price; GitHub per-model credits and Actions minute rates; Copilot Free/Student credit sizes; M365 Copilot Enterprise price and monthly-billed Business price; Copilot Studio PAYG per-credit rate and labels of agent-action/flow/content rows; Gems plan gate; token size of GPT/Gem definitions.

## Follow-ups
- Use the `.md` form of docs pages (worked for developers.openai.com) - much cheaper than parsing HTML.
- Read help.openai.com "ChatGPT rate card (Business credit-based)" and "Using credits for flexible usage (personal)" for credit prices.
- Read GitHub "Copilot AI credits models and pricing" doc and Actions billing for cloud agent.
- Wayback comparisons for chatgpt.com/pricing, github.com/features/copilot/plans, Copilot Studio pricing.
- Microsoft Copilot Studio licensing guide PDF for PAYG credit price.
