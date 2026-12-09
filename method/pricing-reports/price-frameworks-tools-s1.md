# Report: price-frameworks-tools-s1 (checked 2026-12-08)

All 12 pages now have a "## Pricing" section (inserted before "## Sources", sources appended): agno, cloudflare-agents, dify, flowise, haystack, langflow, livekit-agents, llamaindex, mastra, n8n, pipecat, vercel-ai-sdk. Model tokens are excluded from every scenario (billed at L7). Price history was checked only for Agno (CDX) and Cloudflare (changelog cited on the pricing page); the rest say "not checked".

## Per product

### Agno (free, Apache-2.0) - https://www.agno.com/pricing
- Meters: Pro plan (3 seats + 1 live connection) = control plane. Extra seat / extra live connection / SAML SSO add-on.
- Rates: Free $0 (local connections only); Pro $150/mo; +$30/mo per seat; +$95/mo per live connection; SAML SSO $300/mo; Enterprise contact sales.
- Scenarios: S1-S3 n/a (serving costs nothing; "There are no per-event fees, no token fees and no egress fees"). S4: 10 seats = $150 + 7 × $30 = $360/mo (CALCULATED; Pro includes 3 seats; the S3 agent is 1 live connection, included) plus own infra.
- Fine print: the free tier only connects to AgentOS "on your own machine"; a live deployment needs Pro. 14-day trial. 24 distinct Wayback page digests 2025-12-10..2026-11-25 (not diffed).

### Cloudflare Agents - https://developers.cloudflare.com/durable-objects/platform/pricing/ + /workers/platform/pricing/
- Meters: DO requests, DO duration (GB-s at fixed 128 MB), SQLite rows read/written, stored GB-month, Worker requests, Worker CPU ms, $5 account minimum.
- Rates: $0.15/M requests (1M incl.), $12.50/M GB-s (400,000 incl.), $0.001/M rows read, $1.00/M rows written, $0.20/GB-month, Workers $0.30/M requests + $0.02/M CPU ms.
- S1 = $0.00094 (75 GB-s × $12.50/1M + 21 DO req × $0.15/1M + 21 Worker req × $0.30/1M). S2 n/a. S3 = $17.50/mo (450,000 GB-s − 400,000 incl. = 50,000, rounded up to 1M units → $12.50, + $5 minimum; $5.63 without rounding/allowance). S4 = $17.50.
- Fine print: "billable usage is rounded up to the next billable unit"; "Pending I/O operations keep an object in memory for up to 15 minutes each"; WebSocket messages 20:1 billing ratio; SQLite storage billing started Jan 2026 (target 2026-01-07); Free plan hard-fails past limits; spend limits exclude stored data.

### Dify (source-available: modified Apache-2.0) - https://dify.ai/pricing
- Meters: workspace plan, message credits, trigger events, knowledge storage/docs, annotation quota.
- Rates: Professional $59/workspace/mo ($590/yr), Team $159/mo ($1590/yr), Sandbox free, Enterprise contact sales. Credits: 200 / 5,000 / 10,000.
- S1 n/a (credit cost per model call not published: UNVERIFIED). S3 = $59/mo (Professional, BYOK). S4 = $159/mo (Team, 50 members; Professional caps at 3).
- Fine print: licence "you may not use the Dify source code to operate a multi-tenant environment" (1 tenant = 1 workspace) and "you may not remove or modify the LOGO or copyright information". Banner: "We're updating Dify Cloud plan features and limits starting December 14."

### Flowise (Apache-2.0) - https://flowiseai.com/ (Pricing section)
- **Vendor is sunsetting**: https://flowiseai.com/sunset: "we've decided to wind down our operations for Flowise"; code freeze Aug 10 2026, repo archive Aug 31 2026. Cloud shutdown date not stated while plan prices are still on the homepage.
- Rates: Free $0 (100 predictions/mo, 5MB); Starter $35/mo (10,000, 1GB, "First Month Free"); Pro $65/mo (50,000, 10GB, 5 users, +$15/user/mo).
- S1 n/a per call. S2 = $35. S3 = $35 (6,000 predictions). S4 = $65 + 5 × $15 = $140. Overage behaviour UNVERIFIED. /pricing redirects to a sign-in page.

### Haystack -> deepset - https://www.deepset.ai/pricing
- Meters: pipeline hours (also "100 credits in uptime"), files, dev pipelines. Studio free (1 user, 100 pipeline hours, 50 files); Enterprise "Custom / contact us".
- S1-S4 n/a for library; hosted S3/S4 need Enterprise = contact sales.

### Langflow (MIT) - no pricing page (https://www.langflow.org/pricing is HTTP 404)
- Homepage: "sign up for a free cloud account"; no meters/rates published. IBM watsonx Orchestrate / Elite Support mentioned in docs nav, no price. UNVERIFIED. S1-S4 n/a.

### LiveKit Agents - https://livekit.io/pricing (.md version)
- Meters: agent session minutes ($0.01/min after 1,000/5,000/50,000 included), WebRTC participant minutes ($0.0005 Ship / $0.0004 Scale), downstream data ($0.12 / $0.10 per GB), inference credits, recordings $0.005/min, observability $0.00003/entry, telephony $0.01/min, turn detection $0.50/1,000 req.
- Plans: Build $0, Ship from $50, Scale from $500.
- S1 ≈ $0.107 (10 × $0.01 + 10 × $0.0005 + 41 × $0.00003); S3 = $600/mo (Ship: $50 + 55,000 × $0.01; Scale: $500 + 10,000 × $0.01); 24/7 alternative $432; S4 = $600.
- Fine print: concurrency 5/20/up to 600; "Self-hosted agents count against WebRTC participant minutes"; Scale-only region pinning, HIPAA, inference discounts; SSO/SLA Enterprise only. Calculator shows an extra "Observability $0.0100/min" line that conflicts in unit with the per-entry rate (noted, not resolved).

### LlamaIndex (MIT) -> LlamaCloud - https://developers.llamaindex.ai/python/cloud/general/pricing/ , .../billing/
- Meters: credits ($1.50/1,000 PAYG; $1.25/1,000 Pro); parse 1/3/10/25 credits/page; retrieval query 1 credit; chat turn 100; exported page 2; storage 100 credits/GB/day; extract 8-60 credits/page.
- Plans: PAYG $0 (10,000 free credits/mo), Pro $500/mo (400,000), Enterprise contact sales.
- S1 $0.030; S2 $3.00 (+ $4.50/mo storage per GB retained); S3 $165.00 (PAYG: (120,000 − 10,000) × $1.50/1,000) vs Pro $500; S4 $165.
- Fine print: credits "expire one year after purchase"; monthly credits don't carry over; "Parsed files are cached for 48 hours. Re-parsing ... is free."; zero credits pauses jobs (402).

### Mastra (Apache-2.0 core) - https://mastra.ai/pricing
- Meters: memory GB-hours ($0.25), vCPU-hours ($0.25), connections ($0.50), egress ($0.10/GB), observability events ($10/100K). Plans Free / Starter $25 / Team $250 / Enterprise custom. Extra-project prices UNVERIFIED.
- S1 ≈ $0.129; S3 Team $400/mo ($250 + 600 vCPU-h × $0.25; memory within 3,600 GB-h) vs Starter $570; S4 = $400.
- Fine print: assumption that Serverless/sandbox compute meter applies to a hosted agent (page: "For Serverless projects and sandboxes"); "connection" definition not read.

### n8n (Sustainable Use License) - https://n8n.io/pricing/
- Meter: workflow execution ("regardless of complexity"). Prices in EUR: Starter €20/mo (2.5K), Pro €50/mo (10K), Business €667/mo (40K, self-hosted only), Enterprise custom; annual billing.
- S1 = 1 execution (€0.005 effective on Pro); S2 = €20/mo; S3 = €50/mo; S4 = €50/mo.
- Fine print: licence "only for your own internal business purposes or for non-commercial or personal use"; overage "overage charges may apply" (rate unpublished); trial 1,000 executions / 180 s timeout.

### Pipecat (BSD-2-Clause) -> Pipecat Cloud - https://www.daily.co/pricing/pipecat-cloud/
- Meters: active agent minute (agent-1x $0.01, 2x $0.02, 3x $0.03), reserved minute ($0.0005/$0.0010/$0.0015), WebRTC voice ($0.001, free for 1:1 on Pipecat Cloud), voice+video $0.004/participant-min, SIP $0.003-$0.02/min, PSTN $0.018/min, Krisp $0.0015/min after 10k.
- S1 $0.20 (agent-2x) / $0.10 (agent-1x); S3 $1,200 / $600; S4 same. No free plan on the page.
- Fine print: "Reserved agents are always-on. Billing is per reserved minute, and stops only when the reserved agent is turned off."

### Vercel AI SDK (Apache-2.0) -> AI Gateway - https://vercel.com/docs/ai-gateway/pricing
- Meters: tokens passthrough "no markup and no platform fee"; add-ons: team ZDR $0.10/1,000 req, allowlist $0.10/1,000, regional hosting 5%, BYOK-without-fallback $0.20/1,000, traces $0.05/1,000 + $0.50/GB, reporting writes $0.075/1,000.
- S1-S4: gateway fee $0 base; S3 with team ZDR $12.60. Free-credit amount UNVERIFIED. Vercel Functions Active CPU not read.

## UNVERIFIED items
Dify credits-per-model; Dify monthly prices after Dec 14 change; Flowise Cloud shutdown date and overage; Flowise Enterprise; deepset Enterprise price; Langflow cloud rates; Mastra extra-project prices and "connection" meaning; n8n overage rate; Vercel free-credit amount; Pipecat reserved-instance semantics; Vercel Functions Active CPU.

## Pages not finished
None. Price history is "not checked" for 10 of 12 pages (Agno: digests counted only; Cloudflare: SQLite storage billing Jan 2026).

## Follow-ups
Diff Wayback snapshots for Agno, Dify (Dec 14 change), LiveKit, Mastra, Pipecat; read Dify's "what's changing" page; read Vercel Functions Active CPU and Cloudflare Workers AI/Browser/Sandbox meters; check whether Flowise Cloud is still sold.
