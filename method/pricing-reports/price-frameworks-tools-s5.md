# Report: price-frameworks-tools-s5 (L5 tracing/eval and durable execution) - 2026-12-08

All 9 pages have a "## Pricing" section: arize-phoenix, braintrust, langfuse, langsmith, promptfoo, inngest, restate, temporal, trigger-dev. Model tokens are excluded everywhere (billed at L7). Scenario arithmetic is CALCULATED from VERIFIED rates; assumptions are stated.

## Per product

### Langfuse - https://langfuse.com/pricing (+ /pricing-self-host, /docs/administration/billable-units)
- Meter: billable unit = Traces + Observations + Scores + Facet results. Overage "$8/100k units (lower with volume)". Core $29/mo (100k units, 90 days, unlimited users), Pro $199/mo (3 yrs), Teams add-on $300/mo, Enterprise $2,499/mo; Hobby free 50k units, 2 users, 30 days.
- S1: 1 trace + 41 observations = 42 units. Within any plan's allowance; marginal 42 × $8/100,000 = $0.00336.
- S2: 2,000 traces × (1 trace + 2 spans) = 6,000 units -> Hobby $0.
- S3: 6,000 × 42 = 252,000 units (brief's 246,000 spans + 6,000 traces). Core: $29 + (252,000 − 100,000)/100,000 × $8 = $29 + $12.16 = $41.16 (assumes linear per-unit proration; tier rounding not stated).
- S4: Core has unlimited users -> $41.16. If SSO/RBAC needed: Pro + Teams = $199 + $300 + $12.16 = $511.16.
- Self-host: MIT, "Unlimited units / usage", $0 licence (infra not priced).
- Fine print: scores and LLM-as-judge/experiment-created units count ("Traces, observations, and scores count whether your application sends them or Langfuse features such as LLM-as-a-Judge ... create them"); "deleting data or data retention does not lower them"; ingestion throughput 1,000 / 4,000 / 20,000 req/min; Hobby has no overage (cap).

### LangSmith - https://www.langchain.com/pricing (+ docs.langchain.com/langsmith/billing.md, usage-and-billing.md)
- Meters: seat ($39/seat/mo Plus; Developer 1 free seat); base trace 0.005 LSU = $0.005 (from page tooltip "0.005 LSU/base trace", 1 LSU = $1); extended upgrade 0.0025 LSU ($2.50/1k). Included 5k (Developer) / 10k (Plus) base traces. A trace = one execution regardless of span count.
- S1: 1 trace = $0.005 (inside the 10k allowance on Plus: $0).
- S2: 2,000 traces -> Developer free (under 5k), $0.
- S3: 6,000 traces/mo < 10k included -> Plus $39 (1 seat), trace overage $0. If all traces extended: 6,000 × $0.0025 = $15 (allowance treatment of upgrades unclear).
- S4: 10 × $39 = $390 + $0 trace overage = $390 (traces 6,000 < 10,000 included).
- Fine print: auto-upgrades "increase your bill" (online evaluators and automation rules with retention extension on by default; thread-level rules upgrade every trace in the thread; experiments create extended runs); base retention 14 days, extended 180 days; seats "no credit for removed seats"; Agent Server (LangSmith Deployment) Dedicated "charged ... at all times" (Small min 0.5335 LSU/hr ≈ $384/mo at 720 h); "Usage-based pricing replaced per-run and uptime pricing on October 1, 2026".
- Note: the old wiki line "extra traces billed in LSU (0.005 LSU/additional trace)" is consistent; the rate is only in a tooltip in the page HTML, not in visible text.

### Braintrust - https://www.braintrust.dev/pricing
- Meters: processed data (GB ingested; Starter 1 GB then $4/GB; Pro 5 GB then $3/GB); scores (Starter 10k then $2.50/1k; Pro 50k then $1.50/1k); credits ($1 each; Loop/Patterns/built-in models; 10 Starter, 100 Pro); retention beyond 30 days $0.50/GB/mo (Pro). Pro $249/mo; Starter $0. Unlimited users.
- Bytes per trace are not published; ASSUMPTION 100 KB per span (4.1 MB/41-span trace).
- S1: 4.1 MB = 0.0041 GB × $4 = $0.016 marginal on Starter (within 1 GB included: $0).
- S2: 2,000 traces × 2 spans × 100 KB = 0.4 GB (+0 scores) -> Starter $0.
- S3: 6,000 × 4.1 MB = 24.6 GB. Starter: (24.6 − 1) × $4 = $94.40 (14-day retention). Pro: $249 + (24.6 − 5) × $3 = $249 + $58.80 = $307.80. 6,000 scores (if 1/trace) inside both allowances.
- S4: unlimited users -> same as S3: Starter $94.40 / Pro $307.80 (Pro needed for 30-day retention, RBAC basics).
- Fine print: "After you exceed your monthly quota, deleting data does not lower processed data"; Starter hard stop on credit features without on-demand usage; credits "reset monthly and don't roll over"; Loop/Patterns consume credits "even with your own provider key"; SAML SSO, BAA, SLA Enterprise only.

### Arize Phoenix / Arize AX - https://arize.com/pricing
- Phoenix: Elastic License 2.0 (source-available), $0; no hosting for third parties. AX Free $0 (25k spans, 1 GB, 15 days), AX Pro $50/mo (50k spans, 10 GB, 30 days, 25 Signal issues), Enterprise custom. Unlimited users.
- Overage rate beyond included spans/GB NOT published -> UNVERIFIED.
- S1: 41 spans ≤ 25k -> $0. S2: 4,000 spans -> $0 (AX Free). S3: 246,000 spans > 50k Pro: overage rate unpublished -> n/a (Pro $50 + unknown overage; Enterprise "Custom"). S4: same as S3; users unlimited. Phoenix self-hosted: all scenarios $0 licence + own infra.

### Temporal - https://temporal.io/pricing (+ docs.temporal.io/cloud/pricing, /cloud/actions.md)
- Meters: Action ($50/M, volume tiers on Business+ down to $25/M), Active Storage $0.042/GBh, Retained Storage $0.00105/GBh, support plan (Developer 10% of usage; Business greater of $500/mo or 10%).
- Actions assumption from the Actions docs: workflow start 1 + each activity "started or retried" 1 = 1 + 41 = 42 Actions per run. (The brief's "roughly 2 actions per activity" is not supported by the docs: no separate activity-completion Action is listed; retries and heartbeats that reach the server add Actions.)
- S1: 42 × $50/1,000,000 = $0.0021; Developer +10% = $0.00231 (storage negligible).
- S2: n/a.
- S3: 6,000 × 42 = 252,000 Actions × $50/M = $12.60. Storage ASSUMPTION 100 KB history/run: Active 6,000 × 0.0001 GB × (10/60 h) = 0.1 GBh × $0.042 = $0.004; Retained 6,000 × 0.0001 GB = 0.6 GB × ~360 h (15-day average) = 216 GBh × $0.00105 = $0.227. Consumption ≈ $12.83; Developer plan +10% = $1.28 -> ≈ $14.11/mo. Business plan: greater of $500 or 10% = $500 + $12.83 consumption, with 2.5M Actions allowance (-> bill $500 min).
- S4: no per-seat charge; same as S3 ≈ $14.11 (SAML SSO included; SCIM +$500/mo).
- Fine print: Fairness "additional 0.1 Action ... per Action" for every Action in the namespace; HA replica "2x multiplier"; Schedules 3 Actions/run; Provisioned Capacity minimum 360,000 Actions/hr per extra TRU; "$150 in credits" for 90 days; "No features locked behind plan upgrades"; Developer has no base fee (no minimum), Business minimum $500/mo.

### Inngest - https://www.inngest.com/pricing
- Meter: execution = per function run + per step ("A function with 5 step.run() calls uses 6 executions"). Pro $99/mo 1M executions then $50/M; Business $499/mo 10M then $25/M; Free 50k, hard stop. Seats Pro 15 then $10; concurrency 100 then $25 per 25 steps.
- S1: 1 + 41 = 42 executions -> $0.0021 at $50/M (inside Free).
- S2: n/a.
- S3: 6,000 × 42 = 252,000 executions -> exceeds Free 50k (pauses); Pro $99 (1M included) = $99.
- S4: 10 seats ≤ 15 -> $99.
- Fine print: Free plan "execution pauses once you hit the free quota"; "count steps, not just runs"; Pro overage tiers "$0.000050 down to $0.000015 per execution"; HIPAA and Datadog ($300) are add-ons; span data overage rate not published; concurrency 5/100/500 steps; sandbox compute $0.000011/vCPU-s + $0.000003/GB-s. Licence: SSPL with Apache 2.0 Future License (repo LICENSE.md header).

### Restate - https://restate.dev/pricing
- Meter: durable action (invocation, completion, each ctx.run, awakeable, sleep, RPC, promise, state get/set; +1 per started 64 KiB payload). Free: 100k actions/month. Paid plan prices and overage rates NOT retrievable (page text lacks the table; Wayback 2026-11-20 identical) -> UNVERIFIED.
- Action assumption: 1 invocation + 1 completion + 41 ctx.run = 43 actions/run.
- S1: 43 actions -> within Free: $0. S2: n/a. S3: 6,000 × 43 = 258,000 actions > 100k Free -> paid plan, price UNVERIFIED (n/a). S4: same, n/a.
- Licence: Business Source License 1.1 (not OSI open source); use grant forbids a "Public Restate Platform Service".

### Trigger.dev - https://trigger.dev/pricing
- Meters: compute seconds by machine (default Small 1x 0.5 vCPU/0.5 GB $0.0000338/s); invocation $0.000025/run; plans Free $0 ($5 credits), Hobby $10 ($10 credits), Pro $50 ($50 credits; 25 seats then $20/seat; 200 concurrent then $10 per 50).
- S1: 600 s × $0.0000338 = $0.02028 + $0.000025 = $0.020305 per run.
- S2: n/a.
- S3: 1,000 compute-h = 3,600,000 s × $0.0000338 = $121.68; invocations 6,000 × $0.000025 = $0.15; usage $121.83. Pro: $50 plan with $50 credits applied -> $50 + ($121.83 − $50) = $171.83 (assumes credits offset usage as the page "credits included" implies; Hobby: $10 + ($121.83 − $10) = $121.83, 5 members, 50 concurrent runs).
- S4: 10 seats: Hobby caps at 5 team members -> Pro 25 seats included: $171.83.
- Fine print: wall-clock billing while waiting on an API/LLM; wait.for/until > 5 s not billed, ≤ 5 s billed; subtask waits checkpointed and unbilled; DEV runs not charged; Free: out of credits means upgrade; HIPAA BAA $500/mo; billing alerts at 75/90/100/200/500% (alerts only); 1,500 API requests/min all plans. Apache-2.0.

### Promptfoo - https://www.promptfoo.dev/pricing/
- MIT open source ("Community Free Forever"), red-team cap "10k probes/month" free; Enterprise and On-Premise "Custom", contact sales. Probe = "a single request made to your target system during red team testing".
- S1-S4: n/a (free software; no published hosted price; model calls billed at L7). S1 with 41-call red-team = 41 probes of the 10k free.

## Fine print worth surfacing (quotes)
- LangSmith: "Auto-upgrades increase your bill." (https://docs.langchain.com/langsmith/usage-and-billing.md)
- Langfuse: "Units are counted when Langfuse ingests them, so deleting data or data retention does not lower them." (https://langfuse.com/docs/administration/billable-units.md)
- Braintrust: "After you exceed your monthly quota, deleting data does not lower processed data." (https://www.braintrust.dev/pricing)
- Temporal: "an additional 0.1 Action is charged per Action in that Namespace during each hour the feature is on" (Fairness); HA "2x multiplier" (https://docs.temporal.io/cloud/pricing)
- Inngest: "On Free, there's no metered overage — execution pauses once you hit the free quota" (https://www.inngest.com/pricing)
- Trigger.dev: "a wait of 5 seconds or less is billed in full" (https://trigger.dev/pricing)
- Restate: "one action per started 64KiB of data" (https://restate.dev/pricing)

## UNVERIFIED / gaps
- Arize AX: overage rates beyond included spans/GB; Free/Pro behaviour at the cap.
- Restate: all paid-plan prices and overage rates (price table not in retrievable page text). Needs a rendered-browser read or sales contact.
- Braintrust: bytes per trace (S1-S4 use a 100 KB/span assumption); "model and token rates" section not captured.
- Langfuse: volume-discount tiers ("lower with volume"); Core/Pro overage rounding granularity.
- LangSmith: per-trace rate read from page HTML tooltip only (not visible text); hourly ingestion limits values not captured.
- Price history: Wayback CDX queries failed (connection error / empty output) for langfuse.com/pricing and temporal.io/pricing; "not checked" on all pages. One dated change found: LangSmith Agent Server moved to LSU usage pricing on 2026-10-01 (docs note). Restate Wayback 2026-11-20 snapshot has no price table either.
- Promptfoo: whether cap is hard stop; Enterprise probe pricing.

## Housekeeping
- Temporary text extracts I could not delete (rm needs approval): pricing/reports/_tmp_bt.txt, _tmp_ar.txt, _tmp_tp.txt, _tmp_tpd.txt, _tmp_in.txt, _tmp_td.txt, _tmp_rs.txt - safe to delete.
- Existing wiki claims noticed but not edited (no deletions): langfuse.md "Limits and gotchas" says enterprise features are paid cloud features; the self-host pricing page now lists Enterprise SSO and SSO enforcement as included in the free OSS edition.

## Follow-ups
- Re-run Wayback CDX for all nine pricing URLs when archive.org is reachable.
- Read Restate pricing table with a rendered browser.
- Capture Braintrust "detailed pricing, model and token rates" and LangSmith ingestion-limit table.
