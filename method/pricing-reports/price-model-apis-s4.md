# price-model-apis-s4 report (Sonnet) - Gateways and Hugging Face
Date: 2026-12-08. Pages written (each has "## Pricing" before "## Sources", sources appended): openrouter, litellm, portkey, cloudflare-ai-gateway, hf-inference-providers, hugging-face-hub, tgi.
Note: the brief said hf-inference-providers is page 5 and "hugging-face-hub" page 6; the real file slug is `hugging-face-hub.md` (used).

## Per product
| product | pricing URL | evidence quality | headline |
|---|---|---|---|
| openrouter | https://openrouter.ai/pricing ; https://openrouter.ai/docs/faq.md ; https://openrouter.ai/docs/api_reference/limits.md ; https://openrouter.ai/api/v1/models | VERIFIED (pricing page JSON-LD FAQ + FAQ md + limits md + model API) | no token markup; card 5.5% ($0.80 min), crypto 5%; Business plan 8% on credit purchases; BYOK 5% above $25,000/month list-price allowance; free models 20 req/min, 50/day (<10 credits) or 1000/day (>=10 credits); credits may expire after one year; Enterprise contact sales |
| litellm | https://docs.litellm.ai/docs/enterprise | VERIFIED | OSS MIT $0; Enterprise "Pricing is based on usage. Contact us"; SSO free up to 5 users; 30-day free trial; "For teams with 100+ users or 10+ production AI use cases" |
| portkey | https://docs.portkey.ai/docs/product/product-feature-comparison.md (portkey.ai/pricing now redirects to Palo Alto Networks Prisma AIRS AI Gateway page, no prices) | VERIFIED (docs table), check-marks for features did not render | Dev free 10K req/month, 3-day retention; Pro $49/month 100K req, 30-day retention, overage $9 per 100K up to 3M; Enterprise custom. Portkey is now branded Prisma AIRS AI Gateway (GA July 16, 2026 per PAN page) |
| cloudflare-ai-gateway | https://developers.cloudflare.com/ai-gateway/reference/pricing/ ; https://developers.cloudflare.com/observability/pricing/ | VERIFIED | core features free; Unified Billing 5% on credits; logs: legacy 100,000 (Free) / 10,000,000 per gateway (Paid); new gateways on Workers Logs priced $0.25/GB ingestion beyond 50 GB, $0.10/GB-month beyond 10 GB-month |
| hf-inference-providers | https://huggingface.co/docs/inference-providers/pricing.md | VERIFIED | pass-through, no markup; PRO $2.00/month, Team/Enterprise $2.00/seat credits; free none (was $0.10 in Dec 2025) |
| hugging-face-hub | https://huggingface.co/pricing | VERIFIED (page text) | PRO $9/month, Team $20/user/month, Enterprise $500/user/month; storage public $12 / private $18 per TB-month base (discounts at 50/200/500 TB); Endpoints T4 $0.50/h, L4 $0.80/h, A100 $2.50/h, H200 $5.00/h; Spaces T4 small $0.40/h, A10G small $1.00/h, A100 large $2.50/h |
| tgi | https://raw.githubusercontent.com/huggingface/text-generation-inference/main/LICENSE ; https://huggingface.co/pricing | VERIFIED | Apache-2.0 (LICENSE file on main, "Copyright 2022 Hugging Face"); repo archived/maintenance mode; paid route = Inference Endpoints GPU hours |

## Scenarios S1-S4 (gateways; CALCULATED)
Base model for the gateway scenarios: `anthropic/claude-sonnet-5.5` as listed on OpenRouter (SECONDARY for Anthropic's own list price, VERIFIED as OpenRouter's rate; OpenRouter says it passes provider list prices through): input $2.00 / 1M tokens, output $10.00 / 1M tokens, cache read $0.10 / 1M tokens, cache write 5-minute $2.50 / 1M tokens, 1-hour $4.00 / 1M tokens. Cheapest-model case: `anthropic/claude-haiku-5.5`: input $0.10 / 1M, output $0.50 / 1M, cache read $0.01 / 1M, cache write 5-minute $0.125 / 1M, 1-hour $0.20 / 1M; for prompts of 100,000 tokens or more the model list shows $0.50 / $2.50 / cache read $0.05 (not applied below because every scenario request is assumed to be under 100k prompt tokens; S2/S3 sizes are totals, split into requests unknown).
Token cost before gateway fee (provider price):
- S1 Sonnet: 60,000 x $2.00/1M = $0.12; 8,000 x $10/1M = $0.08; total $0.20. Haiku: 60,000 x $0.10/1M = $0.006; 8,000 x $0.50/1M = $0.004; total $0.010. 20 tool calls: no per-call fee at any of these gateways (web search at OpenRouter would be $0.01 per search, unit UNVERIFIED, not used).
- S2 Sonnet: 0.5M x $2.00 = $1.00; 0.5M x $0.10 = $0.05; 0.1M x $10 = $1.00; total $2.05. Haiku: 0.5M x $0.10 = $0.05; 0.5M x $0.01 = $0.005; 0.1M x $0.50 = $0.05; total $0.105. Cache write rate (ignored): Sonnet $2.50 / 1M (5m), Haiku $0.125 / 1M (5m).
- S3 no cache Sonnet: 360M x $2.00/1M = $720; 48M x $10/1M = $480; total $1,200 per month. With 80% cache reads: 72M x $2.00 = $144; 288M x $0.10 = $28.80; + $480 = $652.80. Haiku no cache: 360 x $0.10 = $36; 48 x $0.50 = $24; $60. Haiku cached: 72 x $0.10 = $7.20; 288 x $0.01 = $2.88; + $24 = $34.08.
- S4 Sonnet: team 20M x $2.00/1M = $40; 2M x $10/1M = $20; = $60; + S3 $1,200 = $1,260. Haiku: 20 x $0.10 = $2.00; 2 x $0.50 = $1.00; = $3.00; + $60 = $63.00. No seat fees on OpenRouter/Cloudflare/HF credits (HF PRO/Team seats are separate and only if you use HF).

Gateway fee applied (CALCULATED = provider price x (1 + fee)):
| scenario | provider price Sonnet 5.5 | OpenRouter card 5.5% | OpenRouter crypto 5% | OpenRouter BYOK (<$25,000/month) | Cloudflare Unified Billing 5% | Cloudflare BYOK / LiteLLM OSS / HF Inference Providers | provider price Haiku 5.5 | OpenRouter card 5.5% | Cloudflare 5% |
|---|---|---|---|---|---|---|---|---|---|
| S1 | $0.20 | $0.211 (0.20 x 1.055) | $0.21 | $0.20 | $0.21 | $0.20 | $0.010 | $0.01055 | $0.0105 |
| S2 | $2.05 | $2.16275 | $2.1525 | $2.05 | $2.1525 | $2.05 | $0.105 | $0.110775 | $0.11025 |
| S3 no cache | $1,200 | $1,266.00 | $1,260.00 | $1,200 | $1,260.00 | $1,200 | $60 | $63.30 | $63.00 |
| S3 80% cache reads | $652.80 | $688.70 (652.80 x 1.055 = 688.704) | $685.44 | $652.80 | $685.44 | $652.80 | $34.08 | $35.95 | $35.78 |
| S4 (no cache) | $1,260 | $1,329.30 | $1,323.00 | $1,260 | $1,323.00 | $1,260 | $63 | $66.47 | $66.15 |
Caveats: OpenRouter card fee has a $0.80 minimum per purchase, so S1/S2 sized top-ups cost more than 5.5%; the percentage applies to credits bought, not usage. OpenRouter Business plan: 8% instead of 5.5% on credit purchases (S3 no cache: $1,200 x 1.08 = $1,296). LiteLLM Enterprise: contact sales (n/a). Hugging Face Inference Providers: no fee, but claude models were not checked as available there (UNVERIFIED), so the provider price column applies only if the model is served. Cache discount passes through at OpenRouter (docs); Cloudflare/LiteLLM/HF pass through is not independently verified for cache.
Portkey (requests, not tokens; token costs are the upstream provider's): S1 = 1 to 21 gateway requests (1 per model call; 20 tool calls = up to 21 model calls if each tool result returns to the model) - unknown, stated as range. S3 = 200 sessions x 30 days = 6,000 sessions per month: at 1 request/session = 6,000 requests, within Dev 10K, $0; at 21 requests/session = 126,000 requests: Pro $49 + overage for 26,000 over 100,000 -> 1 block of 100K at $9 (assuming rounding up to whole blocks, UNVERIFIED) = $58. S4: team request counts not given in the scenario; n/a. Enterprise: contact sales.
TGI/Hub/Endpoints: S1-S4 n/a (per hour, not per token). Illustration only: an always-on T4 Endpoint = $0.50 x 720 h = $360 per month.

## METERS list (meter as vendor names it | function it measures | products)
| meter | function | products |
|---|---|---|
| Credit purchase fee (card 5.5%, $0.80 min; crypto 5%) | funding the prepaid balance, not usage | openrouter |
| Business platform fee (8% on credit purchases) | funding the balance on Business plan | openrouter |
| BYOK fee (5% of list-price inference above $25,000/month allowance) | routing calls through your own provider key | openrouter |
| Free-model requests (per minute, per day) | rate caps on `:free` models, tier set by credits purchased | openrouter |
| Unified Billing credit fee (5%) | funding provider credits through Cloudflare | cloudflare-ai-gateway |
| Logs stored (count; 100,000 total Free / 10,000,000 per gateway Paid) | stored request logs (legacy gateways) | cloudflare-ai-gateway |
| Ingestion GB ($0.25/GB beyond 50 GB per cycle) and storage GB-month ($0.10 beyond 10 GB-month) | logs/traces data volume (Observability, new gateways) | cloudflare-ai-gateway |
| Guardrails (Workers AI tokens with llama-guard-3-8b) | safety scan of prompt and response | cloudflare-ai-gateway |
| Requests per Month (Dev 10K, Pro 100K, $9 per extra 100K) | gateway requests logged by the hosted app | portkey |
| Retention Period (3 / 30 days / custom) | how long logs are kept | portkey |
| Enterprise licence key (contact sales) | self-hosted governance features (SSO beyond 5 users, audit logs, admin roles) | litellm |
| Included monthly credits ($2.00 PRO; $2.00 per seat Team/Enterprise) | prepaid compute credit shared with Endpoints, Spaces, Jobs | hf-inference-providers |
| compute time x hardware price (hf-inference) | CPU inference seconds | hf-inference-providers |
| Seat ($9 PRO, $20 Team per user, $500 Enterprise per user per month) | access features, SSO, storage multiples | hugging-face-hub |
| Storage per TB-month (public $12, private $18, tiered discounts) | stored bytes in repos/Buckets (egress/CDN included) | hugging-face-hub |
| Hourly hardware price (Spaces/Jobs and Inference Endpoints) | GPU/CPU time allocated | hugging-face-hub, tgi (as the paid route) |
| Licence (Apache-2.0) | no fee, commercial use allowed | tgi |

## UNVERIFIED items
- OpenRouter: batch discount and whether batch is cheaper (page says per-model, rate not read); regional (eu./us.) uplift if any; `web_search` unit ($0.01 field has no unit in the API); exact Business plan feature list beyond FAQ text; whether the in-flight budget thresholds are stated numerically (they are not).
- LiteLLM: any hosted/managed paid plan; Enterprise per-user or per-request rates (contact sales).
- Portkey: which plan includes SSO/SCIM/audit logs/VPC (check-marks did not render in the text); whether cached/failed/retried calls count as "requests"; whether overage rounds up to whole 100K blocks; Gateway 2.0 licence changes.
- Cloudflare: Workers Paid plan fee; Workers AI per-token rate for Guardrails; Logpush rate; Unified Billing supported-provider list.
- HF Inference Providers: per-model provider rates; per-tier rate limits; whether free monthly credit changed exactly when.
- HF Hub: free-account storage caps, API rate limit numbers, Endpoints scale-to-zero billing, whether Enterprise "$500 /month per user" is a list price or an indicative starting price (page also says "Talk to sales").
- TGI: HFOIL history dates (not visible in current LICENSE); whether current Inference Endpoints still use TGI by default.
- Wayback: archive.org fetches failed (exit 7, connection) after the first two snapshots, so OpenRouter, LiteLLM, Portkey and HF pricing history were not content-compared. Only Cloudflare (20251221) and HF Inference Providers (20251201) snapshots were compared.

## Findings the lead should know
- Portkey has been rebranded Prisma AIRS AI Gateway under Palo Alto Networks; portkey.ai/pricing now redirects to a Palo Alto page. The existing portkey page said acquisition status "unknown" (page content left in place; I added the redirect and branding evidence only in the Pricing section). Suggest the lead update the Portkey vendor/overview text.
- Cloudflare AI Gateway log pricing changed in this window (details in the page history table); Observability pricing starts 2026-12-01.
- HF Inference Providers: free-user credit $0.10 (Dec 2025) removed.
- OpenRouter model-list `pricing` field has per-prompt-size `overrides` (e.g. claude-haiku-5.5 at >=100,000 prompt tokens: $0.50 in / $2.50 out) - a long-context surcharge visible at the gateway.

## Follow-ups
- Re-run Wayback content comparisons for openrouter.ai/pricing, huggingface.co/pricing, docs.litellm.ai/docs/enterprise and portkey.ai/pricing when archive.org responds (use `web/<ts>id_/<url>` and compare headline fees).
- Read Cloudflare Workers AI pricing for Guardrails cost and the Workers Paid plan fee.
- Read https://openrouter.ai/docs/guides/overview/auth/byok.md and the Batch quickstart for discounts; read HF Inference Endpoints docs for scale-to-zero billing.
- Pull per-model rates for an open model (e.g. one served on HF Inference Providers) to complete a gateway comparison with a real provider.
- Fix the Cloudflare page text elsewhere: Capabilities still says "Pricing and BYOK pages not read" (left untouched; not deleted).
