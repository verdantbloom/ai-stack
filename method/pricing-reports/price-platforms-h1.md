# price-platforms-h1 — Wayback price history (mechanical pass)

Clerk run, 2026-12-08. No wiki pages edited. Access date for all lookups: 2026-12-08.

Method notes:
- Resolve check: `curl -L` with a Mozilla user agent, final URL recorded.
- Digests: CDX list from `from=20251201`, collapsed on digest. "Distinct digests" = distinct digest values in the list (a digest can recur when a page flips back to an earlier state).
- Closest snapshots: archive.org availability API for ts 20251208, 20260308, 20260608, 20260908.
- Snapshot reads: the Wayback host (`web.archive.org`) refused connections (curl exit 7) for snapshot fetches after the first lookups, and the CDX/availability host did the same later in the run. Where a snapshot could not be read, the report says so. Nothing below is a price value taken from a snapshot unless it says so.

---

### agentforce

resolves: 200 https://www.salesforce.com/agentforce/pricing/?bc=OTH (live)

digests since 2025-12-01: 31 distinct (first timestamp of each digest, in order):
20251201004038 (3I42…, recurs through the list), 20260216145245, 20260217043840, 20260219232147, 20260220070632, 20260221060940, 20260221145505, 20260221222455, 20260222082610, 20260222102319, 20260223172202, 20260225190653, 20260301004400, 20260302104840, 20260307091006, 20260307152704, 20260317141846, 20260318181449, 20260330150821, 20260421072729, 20260423103600, 20260506093932, 20260507035255, 20261010010221, 20261111163723, 20261202142308, 20261203142242, 20261204142428, 20261205141830, 20261206142515, 20261206224318.
Note: the newest row (20261207091529) carries the same digest as the oldest (3I42…). Digest 3I42… recurs about 30 times across the list, so it is probably a recurring capture state, not a stable content version.

snapshots:
- 20251208 -> http://web.archive.org/web/20251031081813/https://www.salesforce.com/agentforce/pricing/ (2025-10-31 capture)
- 20260308 -> http://web.archive.org/web/20260307152704/https://www.salesforce.com/agentforce/pricing/
- 20260608 -> http://web.archive.org/web/20260507035255/https://www.salesforce.com/agentforce/pricing/
- 20260908 -> http://web.archive.org/web/20261010010221/https://www.salesforce.com/agentforce/pricing/

changes: not compared. Snapshot text could not be read: the first snapshot fetch (20251201004038 and 20261207091529, both 3I42…) failed with exit 7 and the Wayback host then refused every connection. Follow-up: re-fetch 20251201004038 and 20261207091529 (same digest, so a single read would cover both) and the 20260307152704 snapshot once the host is reachable.

---

### azure-ai-foundry-agent-service

resolves: 200 https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/

digests since 2025-12-01: not obtained (CDX host unreachable, curl exit 7, on every retry)

snapshots (archive.org availability API; 4 closest captures):
- 20251208 -> http://web.archive.org/web/20260117040252/https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ (note: closest to 2025-12-08 is 2026-01-17)
- 20260308 -> http://web.archive.org/web/20260312102941/https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
- 20260608 -> http://web.archive.org/web/20260609174118/https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
- 20260908 -> http://web.archive.org/web/20260904175332/https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/

changes: not compared (snapshot text not readable; web.archive.org refused connections, exit 7).

---

### bedrock-agentcore

resolves: 200 https://aws.amazon.com/bedrock/agentcore/pricing/

digests since 2025-12-01: not obtained (CDX host unreachable)

snapshots:
- 20251208 -> http://web.archive.org/web/20251129132810/https://aws.amazon.com/bedrock/agentcore/pricing/ (note: closest to 2025-12-08 is 2025-11-29)
- 20260308 -> http://web.archive.org/web/20260312122716/https://aws.amazon.com/bedrock/agentcore/pricing//
- 20260608 -> http://web.archive.org/web/20260614023840/https://aws.amazon.com/bedrock/agentcore/pricing/
- 20260908 -> http://web.archive.org/web/20260909054922/https://aws.amazon.com/bedrock/agentcore/pricing/

changes: not compared (snapshot text not readable).

---

### bedrock-agents

resolves: 200 https://aws.amazon.com/bedrock/pricing/

digests since 2025-12-01: not obtained (CDX host unreachable)

snapshots:
- 20251208 -> http://web.archive.org/web/20251208185759/https://aws.amazon.com/bedrock/pricing/
- 20260308 -> http://web.archive.org/web/20260309021355/https://aws.amazon.com/bedrock/pricing/
- 20260608 -> http://web.archive.org/web/20260608234438/https://aws.amazon.com/bedrock/pricing/
- 20260908 -> http://web.archive.org/web/20260909003245/https://aws.amazon.com/bedrock/pricing/

changes: not compared (snapshot text not readable).

---

### claude-managed-agents

resolves: 200 https://platform.claude.com/docs/en/about-claude/pricing

digests since 2025-12-01: not obtained (CDX host unreachable)

snapshots:
- 20251208 -> http://web.archive.org/web/20251209001552/https://platform.claude.com/docs/en/about-claude/pricing
- 20260308 -> http://web.archive.org/web/20260308001328/https://platform.claude.com/docs/en/about-claude/pricing
- 20260608 -> http://web.archive.org/web/20260608233204/https://platform.claude.com/docs/en/about-claude/pricing
- 20260908 -> http://web.archive.org/web/20260909000250/https://platform.claude.com/docs/en/about-claude/pricing

changes: not compared (snapshot text not readable).

---

### crewai-amp

resolves: 200 https://crewai.com/pricing (final URL dropped the `www.`; the requested URL was https://www.crewai.com/pricing)

digests since 2025-12-01: not obtained (CDX host unreachable)

snapshots:
- 20251208 -> http://web.archive.org/web/20260119213230/https://www.crewai.com/pricing (note: closest to 2025-12-08 is 2026-01-19)
- 20260308 -> http://web.archive.org/web/20260311165522/https://crewai.com/pricing
- 20260608 -> http://web.archive.org/web/20260610161350/https://crewai.com/pricing
- 20260908 -> http://web.archive.org/web/20260905112132/https://crewai.com/pricing

changes: not compared (snapshot text not readable).

---

### digitalocean-managed-agents

resolves: 200 https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/

digests since 2025-12-01: not obtained (CDX host unreachable)

snapshots: all four lookups returned the same capture, 20261012223957 (so no capture between 2025-12 and 2026-10 was found by the availability API):
- 20251208 -> http://web.archive.org/web/20261012223957/https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/
- 20260308 -> same as above
- 20260608 -> same as above
- 20260908 -> same as above

changes: not compared (only one capture is known, and it is later than the requested window).

---

### gemini-enterprise-agent-runtime

resolves: 200 https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing

digests since 2025-12-01: not obtained (CDX host unreachable)

snapshots (first lookups hit HTTP 429; retried later and got these):
- 20251208 -> http://web.archive.org/web/20260422193411/https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing (note: closest to 2025-12-08 is 2026-04-22)
- 20260308 -> http://web.archive.org/web/20260422193411/https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing (same capture as above)
- 20260608 -> http://web.archive.org/web/20260609074016/https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
- 20260908 -> http://web.archive.org/web/20260909113958/https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing

changes: not compared (snapshot text not readable).

---

### gemini-enterprise-agent-runtime (older page)

resolves: 200 https://cloud.google.com/vertex-ai/pricing (the 200 is the final URL after redirect: `curl -L` ended at https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing, so this URL redirects to the newer page)

digests since 2025-12-01: not obtained (CDX host unreachable)

snapshots:
- 20251208 -> http://web.archive.org/web/20251211112743/https://cloud.google.com/vertex-ai/pricing (note: closest to 2025-12-08 is 2025-12-11)
- 20260308 -> http://web.archive.org/web/20260308020149/https://cloud.google.com/vertex-ai/pricing
- 20260608 -> http://web.archive.org/web/20260415093120/https://cloud.google.com/vertex-ai/pricing (note: closest to 2026-06-08 is 2026-04-15)
- 20260908 -> http://web.archive.org/web/20260415093120/https://cloud.google.com/vertex-ai/pricing (same capture as above)

changes: not compared (snapshot text not readable).

---

## Status

- Resolve: all 9 entries checked. All return 200. The two Google entries are one final page (the older URL redirects).
- Wayback snapshot list: all 9 entries have closest-snapshot results (4 timestamps each, from the availability API). Digest counts still missing, see below.
- Digest counts: not obtained for any URL. The CDX host (web.archive.org/cdx) refused every connection (curl exit 7).
- Snapshot text: not read for any URL. web.archive.org refused connections, so no price, rate or unit change has been confirmed from a snapshot. Every "changes" entry above is "not compared".

Follow-ups (when the Wayback host is reachable):
1. Retry CDX digests for all nine URLs (from=20251201).
2. Retry the two Google availability lookups, then the snapshot reads.
3. Fetch the oldest and newest snapshots per URL and diff the price text, as the brief asks.
