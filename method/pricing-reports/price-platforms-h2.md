# price-platforms-h2: Wayback price history (mechanical pass)

Checked 2026-12-08. Clerk pass by price-platforms-h2 (Haiku). No wiki page edited, no agents started. Only this file was written.

## Method and limits (read first)

- Resolve check: `curl -s -L -A "Mozilla/5.0"` with HTTP code and final URL.
- CDX digest lists: `http://web.archive.org/cdx/search/cdx?...&collapse=digest`. The `https` host refused connections from this shell, and `http` worked. Counts are CDX rows since 2025-12-01 (`collapse=digest`), so each row is a changed page version.
- Snapshot lookups: `https://archive.org/wayback/available` at 20251208, 20260308, 20260608, 20260908.
- Snapshot reads: WebFetch was not available to this clerk, so I fetched the snapshots with `curl` and extracted text with python3 (scripts and tags stripped, then lines matching price words were printed). This is a text extraction, not a rendered page. Where the extraction lost table labels, I say so and do not attribute rates.
- Connection refusals and HTTP 429 were frequent. Retries with a 15 s backoff were used. A snapshot that did not load is marked "snapshot did not load".
- Evidence labels: VERIFIED = read in a Wayback snapshot today. UNVERIFIED = not read or not comparable.
- Only price, rate, unit and plan changes that I read are listed. Layout-only changes are not reported.

## Summary

| slug | what changed (read) | status |
|---|---|---|
| langgraph-platform (pricing page) | base trace price $0.50 -> $2.50 per 1k; Plus "up to 10 seats" -> "unlimited seats"; by 2026-09 LSU/LCU units and $1.00/LSU | VERIFIED; the date of the base-trace change is bracketed, not pinned |
| langgraph-platform (docs) | extended retention 400 days -> 180 days from 2026-09-14 (docs text) | VERIFIED |
| letta-cloud | Dec 2025 credit plans (Free 5,000 / Pro 20,000 credits) -> Feb 2026 "$20 of monthly API credits" and Max $200 -> Apr 2026 Max Lite $100, API Plan $20, $0.10/active agent/mo, $0.00015/sec tool execution | VERIFIED; change dates bracketed |
| mistral-agents-api | no price rows extracted from readable snapshots | UNVERIFIED (not compared) |
| oci-generative-ai-agents | 2 digests; one readable snapshot | UNVERIFIED (not compared) |
| openai-agents-api | Dec 2025 per-1M-token rates read; Dec 2026 page layout does not show the same rate rows in extraction | VERIFIED for the Dec 2025 rates; newest comparison UNVERIFIED |
| openai-agents-api (docs) | Feb 2026 table "Prices per 1M tokens" read (labels lost); newest snapshot did not load | UNVERIFIED (not compared) |
| snowflake-cortex-agents | PDF: digest list only, as briefed | digests only |
| watsonx-orchestrate | "Starting at $578.00 USD Per month" and "$6,930.00 USD Per month" seen in the 2026-12-06 snapshot only | VERIFIED text; change date UNVERIFIED |
| databricks-agent-bricks | step 1 and CDX count only (as briefed) | digests only |

---

### langgraph-platform

resolves: 200 https://www.langchain.com/pricing
digests since 2025-12-01: 66 (CDX rows, first 20251201221402, last 20261203041320)

CDX timestamps: 20251201221402, 20251220102116, 20251231035022, 20260124093734, 20260202005851, 20260203112921, 20260219044407, 20260227180819, 20260304090202, 20260305021234, 20260305153140, 20260305153142, 20260308004406, 20260309133418, 20260309133419, 20260311163905, 20260402101340, 20260415181554, 20260415181555, 20260415181606, 20260418024812, 20260426100448, 20260501041118, 20260503145719, 20260514134853, 20260519124435, 20260527082947, 20260531083041, 20260607203433, 20260608091151, 20260608112009, 20260609211349, 20260611070201, 20260611180217, 20260614100341, 20260616163225, 20260629225108, 20260706050854, 20260708173005, 20260714173811, 20260717181806, 20260731224213, 20260810094806, 20260821032627, 20260821032637, 20260826022614, 20260903223023, 20260913093532, 20260914111302, 20260919202031, 20260919202032, 20260921161904, 20260921161914, 20260930123801, 20261015105920, 20261019153346, 20261020002913, 20261021195507, 20261022031016, 20261029100059, 20261102050246, 20261104060150, 20261111060035, 20261114031328, 20261124233630, 20261203041320

snapshots:
- 20251208 -> http://web.archive.org/web/20251201221402/https://www.langchain.com/pricing
- 20260308 -> http://web.archive.org/web/20260309133419/https://www.langchain.com/pricing
- 20260608 -> http://web.archive.org/web/20260608112009/https://www.langchain.com/pricing
- 20260908 -> http://web.archive.org/web/20260913093532/https://www.langchain.com/pricing

Read so far: 20251201221402 (oldest), 20260309133419, 20260608112009, 20260913093532, 20261203041320 (newest).

changes (VERIFIED from text):

| date (first snapshot showing new value) | old -> new | snapshot URL |
|---|---|---|
| between 20251201 and 20260309 (not pinned) | base traces: "starting at $0.50 per 1k base traces" -> "cost $2.50 per 1k traces" | 20260309133419 shows $2.50; 20251201221402 shows $0.50 |
| between 20251201 and 20260309 (not pinned) | Plus plan seats: "You can purchase up to 10 seats" -> "You can purchase unlimited seats" | 20251201221402 vs 20260309133419 |
| by 20260913 | billing units: "$0.005 / agent run", "$0.0007 / min per Development deployment", "$0.0036 / min per Production deployment" were in 20251201; 20260913093532 shows "LangChain Storage Units. For traces & storage. $1.00 / LSU", "Database Compute · 0.177 LSU / vCPU-hr", "Database Memory · 0.025 LSU / GiB-hr", "Storage · 0.000123 LSU / GiB-hr", "Includes 5 LCU & 1 LSU of Sandbox usage / mo for free." | 20260913093532 |
| by 20261203 | 20261203041320 shows "LangChain Standard Units. $1.00 / LSU" (the expansion of LSU differs from 20260913: "Storage Units"); "All rates billed per second."; "Includes 8 LSU of Sandbox usage / mo for free."; "Pay-as-you-go model usage via Gateway Credits." The agent-run and deployment per-minute lines from 20251201 were not found in the 20261203 text extraction (not conclusive). | 20261203041320 |
| 20261203041320 | extended retention: "400 Day Data Retention" (20251201) -> "Extended traces have a longer retention period of 180 days." | 20261203041320 |

Plan lines (VERIFIED): 20251201221402: "$0 / seat per month" Developer, "Up to 5k base traces / mo, then pay-as-you-go"; Plus "$39 / seat per month", "Up to 10k base traces / mo". 20261203041320: "$0 / seat", "Up to 5k base traces / mo"; Plus "$39 / seat per month", "Up to 10k base traces / mo", "Add unlimited seats $39 per seat/month"; "$49 / mo" appears in 20260913093532 and 20261203041320 next to "Estimate only" text, with no label I could attribute (not reported as a plan).

Overall: VERIFIED that the base-trace rate changed from $0.50 to $2.50 per 1k between 2025-12-01 and 2026-03-09 (both snapshots read); the exact first snapshot showing $2.50 is not pinned (bracket only).

Snapshot URLs used: http://web.archive.org/web/20251201221402/https://www.langchain.com/pricing (Dec 2025 text); http://web.archive.org/web/20260309133419/https://www.langchain.com/pricing; http://web.archive.org/web/20260608112009/https://www.langchain.com/pricing; http://web.archive.org/web/20260913093532/https://www.langchain.com/pricing; http://web.archive.org/web/20261203041320/https://www.langchain.com/pricing

---

### langgraph-platform (docs)

resolves: 200 https://docs.langchain.com/langsmith/billing
digests since 2025-12-01: 11 (20251205014517, 20260227180201, 20260310093600, 20260415183626, 20260609212742, 20260609213631, 20260808035529, 20260810162337, 20260828121855, 20261019153344, 20261019160859)

snapshots:
- 20251208 -> http://web.archive.org/web/20251205014517/https://docs.langchain.com/langsmith/billing
- 20260308 -> http://web.archive.org/web/20260310093600/https://docs.langchain.com/langsmith/billing
- 20260608 -> http://web.archive.org/web/20260609212742/https://docs.langchain.com/langsmith/billing
- 20260908 -> http://web.archive.org/web/20260828121855/https://docs.langchain.com/langsmith/billing

changes (VERIFIED from text), oldest 20251205014517 vs newest 20261019160859:

| date | old -> new | snapshot URL |
|---|---|---|
| by 2026-10-19 (first newer digest 20260609212742 not read) | "Extended 400 Day Data Retention" -> "Starting September 14, 2026, the maximum long-lived trace retention period for SaaS customers is changing to 180 days. Enterprise customers can still..." | http://web.archive.org/web/20261019160859/https://docs.langchain.com/langsmith/billing |
| 20261019160859 | "Extended traces, 400 days" -> "Extended retention 180 days by default; Enterprise only: customize extended retention period" | same |
| 20251205014517 | "In addition to traces, LangSmith charges for deployed agents via LangSmith Deployment (formerly LangGraph Platform)." Limits: "Personal organizations are limited to 5,000 traces per month until a credit card is added." "Team organizations are given an initial 10,000 traces per month." | http://web.archive.org/web/20251205014517/https://docs.langchain.com/langsmith/billing |

---

### letta-cloud

resolves: 200 https://docs.letta.com/pricing (redirected from https://www.letta.com/pricing)
digests since 2025-12-01: 13 (20251206025752, 20251217031536, 20260115010526, 20260115115138, 20260218152358, 20260311131416, 20260421103215, 20260421103310, 20260626022203, 20260804172300, 20260804172446, 20261026143954, 20261026144325)

snapshots:
- 20251208 -> http://web.archive.org/web/20251206025752/https://www.letta.com/pricing
- 20260308 -> http://web.archive.org/web/20260307091141/https://www.letta.com/pricing
- 20260608 -> http://web.archive.org/web/20260421103310/https://www.letta.com/pricing
- 20260908 -> http://web.archive.org/web/20260421103310/https://www.letta.com/pricing

Read: 20251206025752 (oldest), 20260218152358, 20260421103310. Newest digests 20261026143954 and 20261026144325 did not load after retries; 20260804172300 did not load. Not read: 20260307091141.

changes (VERIFIED from text):

| date (first snapshot showing new value) | old -> new | snapshot URL |
|---|---|---|
| by 2026-02-18 (bracket: 2025-12-06 to 2026-02-18) | Pro: "Pro plan / Pro $20 / month / 20,000 monthly credits" -> "Pro $20 / month / $20 of monthly API credits" | 20260218152358 |
| by 2026-02-18 | plans: Free / Pro / Enterprise (20251206) -> adds "Max $200 / month" (20260218) | 20260218152358 |
| by 2026-04-21 (bracket) | adds "Max Lite $100 / month", "API Plan $20 / month", "$0.10 / active agent / mo", "$0.00015 / sec tool execution" ("Server-side tools on the Letta API incur a credit cost for CPU time"); "Pay-as-you-go pricing for additional models or overage" | http://web.archive.org/web/20260421103310/https://www.letta.com/pricing |
| 20251206 (baseline) | "Free plan / 5,000 monthly credits"; "Credits are a standard cost unit for resources in Letta, such as LLM inference and CPU cycles" | http://web.archive.org/web/20251206025752/https://www.letta.com/pricing |

Note: the Max plan text in 20260421103310 says it is "for personal use only"; developers serving end users should use pay-as-you-go credits.

---

### mistral-agents-api

resolves: 200 https://mistral.ai/pricing/ (redirected from https://mistral.ai/pricing)
digests since 2025-12-01: 155 (first 20251202101529, last 20261208064952)

snapshots:
- 20251208 -> http://web.archive.org/web/20251209011005/https://mistral.ai/pricing
- 20260308 -> http://web.archive.org/web/20260309011913/https://mistral.ai/pricing
- 20260608 -> http://web.archive.org/web/20260610205726/https://mistral.ai/pricing/
- 20260908 -> http://web.archive.org/web/20260909062153/https://mistral.ai/pricing/

changes: not compared. The page is server-rendered JSON in the snapshot text; my extraction returned navigation and FAQ strings, not rate rows. The newest CDX snapshot 20261208064952 did not load. The FAQ in 20251202101529 states "We charge per million tokens processed - both input (your prompts) and out[put]...", which is a unit statement, not a rate. UNVERIFIED for any rate change.

---

### oci-generative-ai-agents

resolves: 200 https://www.oracle.com/artificial-intelligence/enterprise-ai/cost-estimator/ (redirected from the given URL)
digests since 2025-12-01: 2 (20260116170132, 20260301005930)

snapshots:
- 20251208 -> http://web.archive.org/web/20260116170132/https://www.oracle.com/artificial-intelligence/generative-ai/generative-ai-service/pricing/ (closest; no earlier digest in CDX)
- 20260308 -> same as above
- 20260608 -> same as above
- 20260908 -> same as above

Read: 20260116170132 (the only usable digest). 20260301005930 returned a 3,168-byte stub (not parsed). The page in 20260116170132 lists per-unit rows such as "Oracle Cloud Infrastructure Generative AI - xAI - Grok 3 or Grok 4 - Input Tokens — 1,000,000 Tokens" and "AI unit per hour" with "Dedicated AI clusters require a minimum commitment of 744 unit-hours (per cluster)". Rate values were not extracted.

changes: not compared (only one usable digest, so no oldest-vs-newest comparison). UNVERIFIED.

---

### openai-agents-api

resolves: 200 https://openai.com/business/pricing/#api (redirected from https://openai.com/api/pricing/)
digests since 2025-12-01: 198 (first 20251202152004, last 20261207200746)

snapshots:
- 20251208 -> http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/
- 20260308 -> http://web.archive.org/web/20260308192816/https://openai.com/api/pricing/
- 20260608 -> http://web.archive.org/web/20260610055412/https://openai.com/api/pricing/
- 20260908 -> http://web.archive.org/web/20260909122111/https://openai.com/api/pricing/

Read: 20251211143911 (oldest usable), 20261207200746 (newest).

changes (VERIFIED from text):

| date | old -> new | snapshot URL |
|---|---|---|
| 20251211143911 | per-token rates in text: "$1.250 / 1M tokens" with "Cached input: $0.125 / 1M tokens"; "$10.000 / 1M tokens"; "$0.250 / 1M tokens"; "$2.000 / 1M tokens"; "$0.050 / 1M tokens"; "$0.400 / 1M tokens"; "$15.00 / 1M tokens"; "$120.00 / 1M tokens"; "$3.00 / 1M tokens"; "$12.00 / 1M tokens"; "$25.00 / 1M tokens"; "$0.80 / 1M tokens"; "$5.00 / 1M tokens"; "$100.00 / training hour"; "Batch API ... Save 50% on inputs and outputs"; "Priority processing ... pay-as-you-go". Labels of each rate are not all attributable from text. | http://web.archive.org/web/20251211143911/https://openai.com/api/pricing/ |
| 20261207200746 | text extraction shows a plan table: "$20 / month" (a seat plan), "$20/month if billed annually. $25/month if billed monthly." and model names "GPT-6.1 Sol", "GPT-6 Astra", "GPT-6 Sol", "GPT-6 Luna", "GPT-5.6 Sol", "GPT-5.6 Sol Pro", "GPT-5.6 Terra", "GPT-5.6 Luna", "GPT-5 Thinking Mini", labelled "Flexible** Plan: Business / Enterprise". No "/ 1M tokens" rows were matched. | http://web.archive.org/web/20261207200746/https://openai.com/api/pricing/ |

Result: rate-by-rate comparison NOT possible from the 2026-12 text (the per-token rows did not appear in extraction). Treat the per-token rate change as UNVERIFIED. The newest page also names models (listed above) that I did not check against the oldest page's text.

---

### openai-agents-api (docs)

resolves: 200 https://developers.openai.com/api/docs/pricing (redirected from https://platform.openai.com/docs/pricing)
digests since 2025-12-01: 44 (first 20251203020346, last 20261123212825)

snapshots:
- 20251208 -> http://web.archive.org/web/20251209122507/https://platform.openai.com/docs/pricing
- 20260308 -> http://web.archive.org/web/20260207123851/https://platform.openai.com/docs/pricing
- 20260608 -> http://web.archive.org/web/20260207123851/https://platform.openai.com/docs/pricing
- 20260908 -> http://web.archive.org/web/20260207123851/https://platform.openai.com/docs/pricing

Read: 20251203020346 (returned a 7.7 KB stub with no price lines; not a usable oldest), 20260207123851 (a full table, see below). 20261123212825 did not load after retries.

changes:
- 20260207123851 (VERIFIED text): "Text tokens / Prices per 1M tokens." with column headings "Batch Flex Standard Priority" and row headings "Model Input Cached input Output". The rate numbers come through in order, for example "$0.875 / $0.0875 / $7.00", "$0.625 / $0.0625 / $5.00", "$0.125 / $0.0125 / $1.00", "$0.025 / $0.0025 / $0.20", "$10.50 / $84.00", "$7.50 / $60.00". The model names were lost in extraction, so I have not attributed any rate to a model. Snapshot: http://web.archive.org/web/20260207123851/https://platform.openai.com/docs/pricing
- Change in price rows from 2025-12 to 2026-02: UNVERIFIED (no readable oldest table).

---

### snowflake-cortex-agents

resolves: 403 https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf (refused this client; not treated as a removed document)
digests since 2025-12-01: 39 (rows, first 20251211220945, last 20261207115502)

CDX timestamps: 20251211220945, 20251222172434, 20260113111629, 20260124170919, 20260211125844, 20260228140919, 20260317202252, 20260412002327, 20260417193349, 20260421010456, 20260521070501, 20260606225040, 20260616205649, 20260624045522, 20260706143422, 20260710173518, 20260714193226, 20260720110135, 20260731052820, 20260806153231, 20260809061738, 20260812154136, 20260823184344, 20260829101728, 20260906140316, 20260923033456, 20260924133618, 20261002233257, 20261009233102, 20261012232620, 20261023164608, 20261024121622, 20261024121916, 20261031042214, 20261105053258, 20261111163816, 20261123035540, 20261205035031, 20261207115502

snapshots:
- 20251208 -> http://web.archive.org/web/20251211220945/https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf
- 20260308 -> http://web.archive.org/web/20260228140919/https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf
- 20260608 -> http://web.archive.org/web/20260609094506/https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf
- 20260908 -> http://web.archive.org/web/20260906140316/https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf

changes: "digest changes only, as briefed": 39 page versions since 2025-12-01. No PDF snapshot was fetched. Price content not compared.

---

### watsonx-orchestrate

resolves: 200 https://www.ibm.com/products/watsonx-orchestrate/pricing
digests since 2025-12-01: 12 (20251209090048, 20260123181256, 20260305120246, 20260325114316, 20260715205929, 20260725065830, 20260830150319, 20260915142532, 20261005231648, 20261018061728, 20261027155916, 20261206224205)

snapshots:
- 20251208 -> http://web.archive.org/web/20251209090048/https://www.ibm.com/products/watsonx-orchestrate/pricing
- 20260308 -> http://web.archive.org/web/20260305120246/https://www.ibm.com/products/watsonx-orchestrate/pricing
- 20260608 -> http://web.archive.org/web/20260715205929/https://www.ibm.com/products/watsonx-orchestrate/pricing
- 20260908 -> http://web.archive.org/web/20260915142532/https://www.ibm.com/products/watsonx-orchestrate/pricing

Read: 20251209090048, 20260305120246, 20260715205929 (text extraction found no "$" amounts or "per month" lines in any of the three); 20261206224205 (newest).

changes:

| date | old -> new | snapshot URL |
|---|---|---|
| 20261206224205 (first read) | "Pricing: Starting at $578.00 USD Per month" and "Pricing: Starting at $6,930.00 USD Per month" with "Monthly active users", "Messages per month", "20,000 compute credits", "15,000 API credits" | http://web.archive.org/web/20261206224205/https://www.ibm.com/products/watsonx-orchestrate/pricing |
| between 2026-07-15 and 2026-12-06 (not pinned) | no "$" amounts in the three earlier snapshots I read, so the change date is UNVERIFIED (the earlier pages may render the prices in a way my extraction missed) | 20260715205929 |

---

### databricks-agent-bricks

step 1 only, as briefed.
resolves: 200 https://www.databricks.com/product/pricing
CDX: 84 digests since 2025-12-01 (first 20251209044212, second 20251218203636, third 20251219075334, then 20260103183808, 20260109111436, and so on; last row not transcribed).
snapshots:
- 20251208 -> not looked up (first CDX digest after the date is 20251209044212)
- 20260308 -> not looked up
- 20260608 -> not looked up
- 20260908 -> http://web.archive.org/web/20260911171334/https://www.databricks.com/product/pricing

changes: not compared (step 1 and CDX count only, as briefed).

---

## Follow-ups (not done in this pass)

1. langgraph-platform: pin the first snapshot showing "$2.50 per 1k" and the "unlimited seats" text (between 20251201221402 and 20260309133419, about 40 CDX rows).
2. letta-cloud: pin the Pro-credit and Max-plan changes between 20251206025752 and 20260218152358; read 20260307091141 and retry 20261026144325 later.
3. mistral-agents-api: extract the rate table from the JSON in the snapshots (for example by searching for the price keys in the payload) and compare 20251202101529 with the 2026-12 digests.
4. openai-agents-api: extract the per-token table with labels intact (rows and columns) from 20251211143911 and from 20261207200746 to compare rates. Retry 20261123212825 on developers.openai.com.
5. watsonx-orchestrate: find the earliest snapshot with the "Starting at" prices (between 20260715205929 and 20261206224205).
6. oci-generative-ai-agents: retry 20260301005930 and look for a rendered rate table.
7. snowflake-cortex-agents: the PDF returned 403 to this client. A later pass could fetch the PDF text via a different path, if the brief allows it.
