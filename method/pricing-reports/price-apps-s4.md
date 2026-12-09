# price-apps-s4 report (2026-12-08)

All 11 pages now have a "## Pricing" section (inserted before "## Sources"; sources added). Haiku clerk reports (price-apps-h1/h2) did not exist; I ran Wayback "available" myself.

## Per product
| product | pricing URL | evidence quality | licence | paid edition |
|---|---|---|---|---|
| aider | none (https://aider.chat) | VERIFIED licence | Apache-2.0 (LICENSE.txt) | none found |
| anythingllm | https://anythingllm.com/cloud | VERIFIED; history VERIFIED-ARCHIVE | MIT (GitHub API) | Cloud Basic $50/mo, Pro $99/mo, Enterprise contact sales |
| cline | https://cline.bot/pricing | VERIFIED; history VERIFIED-ARCHIVE | Apache-2.0 (GitHub API) | Enterprise = contact sales; Teams $20/user removed |
| goose | none | VERIFIED licence | Apache-2.0 (GitHub API) | none found |
| hermes-agent | https://hermes-agent.nousresearch.com | VERIFIED; portal rates UNVERIFIED | MIT (LICENSE + site) | Nous Portal Plus $20 / Super $100 / Ultra $200 per month, PAYG credits |
| jan | none (/pricing 404) | VERIFIED licence | Apache-2.0 (LICENSE file text; GitHub API says NOASSERTION) | none found |
| librechat | none (/pricing 404) | VERIFIED licence | MIT (GitHub API) | none found |
| lm-studio | https://lmstudio.ai/pricing | VERIFIED; history UNVERIFIED | proprietary app, free for personal/internal business use (Terms) | Bionic+ $20/mo, Pro $100/mo, org seat plans (price not public) |
| open-webui | https://docs.openwebui.com/enterprise (no public price page) | VERIFIED licence text | Open WebUI License (BSD-3 + branding clause, 50-user threshold) | Enterprise licence = contact sales |
| openclaw | none | VERIFIED licence | MIT (GitHub API) | none; "OpenClaw Enterprise" self-hosted & free, pre-1.0 |
| opencode | https://opencode.ai/go , /docs/zen/ , /docs/go/ | VERIFIED; history VERIFIED-ARCHIVE | MIT | Zen PAYG; Go $10, Go Plus $40, Go Teams $20/member (min 2) |

## Scenarios (CALCULATED)
- Software-only products (aider, goose, jan, librechat, openclaw; open-webui and cline unless enterprise): S1-S3 "software free; cost = model API tokens (see L7)"; S4 = $0 + API tokens.
- opencode via Zen (Claude Sonnet 5.5, $2 in / $10 out / $0.10 cache read per 1M): S1 = 60k×2/1M + 8k×10/1M = $0.12+$0.08 = $0.20. S2 = 500k×2/1M + 500k×0.10/1M + 100k×10/1M = 1.00+0.05+1.00 = $2.05. S3 = 6,000×$0.20 = $1,200 (360M×2/1M=720; 48M×10/1M=480). S4 = 10×(2M×2/1M + 200k×10/1M)=10×$6=$60, +$1,200 = $1,260 (+4.6%+$0.31 per top-up). Go Teams alternative: 10×$20 = $200/month (open-weight/Haiku models only; S3 agent does not fit).
- anythingllm Cloud S4: Basic $50 or Pro $99 per month for the instance (no per-seat meter), + API tokens.
- hermes-agent S4: 10×$20 (Plus) = $200/month; fit in "Shared" allowance UNVERIFIED.
- lm-studio S4: 10×$20 (Bionic+) = $200/month; 10×$100 (Pro) = $1,000/month; org seat price contact sales.
- cline S4: $0 OSS + API tokens; Enterprise contact sales (archived Teams 10×$20 = $200 no longer offered).
- open-webui S4: 10 users < 50-user branding threshold → $0 + API tokens.

## Meters list (meter | vendor's name | product)
- subscription allowance, 5-hour window = "5-hour limit" (20% of monthly) | opencode Go
- weekly allowance = "weekly limit" (50%, resets Mon 00:00 UTC) | opencode Go
- monthly dollar allowance per model = "monthly limit" | opencode Go
- tokens in/out/cache read/cache write per 1M | Zen pricing | opencode Zen
- credit purchase fee 4.6% + $0.31 | opencode Zen
- per member seat | "Go Teams $20/member/month" | opencode
- per instance month | Basic / Pro | anythingllm Cloud
- subscription usage multiple ("Shared", "5× Plus", "10× Plus") + cloud machine size | Plus/Super/Ultra | hermes-agent
- subscription usage multiple "5× usage limits"; LM Link device cap 5/20/100 | Bionic tiers | lm-studio
- end-user count in rolling 30 days (≤50) | licence clause 4(i) | open-webui
- inference credits "at cost or BYOK" | Cline provider | cline

## UNVERIFIED items
- Hermes: Nous Portal per-token / per-machine rates; Plus allowance size; Business/Enterprise pages.
- LM Studio: allowance sizes, cloud-credit rate, org seat price; Wayback snapshot 2026-07-16 listed but download failed (curl exit 7 twice), so price history not compared.
- Cline: "ClinePass" (nav link) — https://cline.bot/clinepass was 404; per-model Cline-provider rates.
- OpenCode: credit expiry; Teams/Enterprise console prices; Zen page vs docs disagree on Sonnet 5.5 cache read ($0.20 vs $0.10) — noted on page.
- AnythingLLM: annual price, current seat caps.
- Open WebUI: price history; enterprise price. Jan Agent pricing. LibreChat enterprise/ClickHouse plans.

## Follow-ups
- Re-run Wayback diff for lmstudio.ai/pricing and opencode.ai/go for 20260608/20260908 timestamps.
- Read Nous Portal (portal.nousresearch.com) for per-model and cloud-machine rates.
- Find ClinePass page via Cline docs; Cline provider per-model rates.
- Add L2/L7 cross-links for opencode Zen models once the L7 pages record the same rates (duplicate-rate check).
- Jan Agent product page; LibreChat after ClickHouse deal.
