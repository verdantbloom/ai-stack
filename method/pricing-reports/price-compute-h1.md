# price-compute-h1 — Wayback price-history check, L14 GPU cloud pricing pages

Checked 2026-12-08. Mechanical check only. No wiki page was edited.

**Bottom line:** all 12 URLs have a live status and closest-snapshot timestamps. No rate change is confirmed for any URL. Two blockers stopped the price comparison:
1. `web.archive.org` CDX lists and snapshot fetches refused connections (curl exit 7) on most attempts. `archive.org/wayback/available` answered, and most of its calls worked after a few 429 rate-limit responses.
2. WebFetch was not available in this session, and the project rules bar this agent from starting sub-agents. Snapshot bodies were therefore never read. The rate comparison could not be run.

Where the digest count shows the page changed, the change is recorded below as a digest change only, with the rates not determined.

Legend: snapshot columns are the closest Wayback timestamp returned for 20251208 / 20260308 / 20260608 / 20260908. CDX = `web.archive.org/cdx` digest list since 2025-12-01 (`collapse=digest`, so repeats are only removed when adjacent).

| URL | live status | snapshots (20251208 / 20260308 / 20260608 / 20260908 closest) | distinct digests since 2025-12 | changes found (date \| old -> new \| snapshot URL) |
|---|---|---|---|---|
| https://modal.com/pricing | 200 https://modal.com/pricing | 20251207092211 / 20260307182204 / 20260609172340 / 20260908025451 | UNKNOWN: CDX refused (exit 7) on 2 attempts | not determined; no digest list and no snapshot fetch |
| https://www.runpod.io/pricing | 200 https://www.runpod.io/pricing | 20251207140114 / 20260313111731 / 20260611044548 / 20260911181522 | UNKNOWN: CDX refused (exit 7) on 2 attempts | not determined |
| https://lambda.ai/pricing | 200, **redirects to** https://lambda.com/pricing | 20251209205428 / 20260310143253 / 20260609001655 / 20260907065809 | UNKNOWN: CDX refused (exit 7) on 2 attempts | not determined |
| https://www.coreweave.com/pricing | 200 https://www.coreweave.com/pricing | 20251216064621 / 20260313081744 / 20260609091229 / 20260907065857 | 93 (hand count of 99 rows) | digest changes only; rates not determined (snapshot fetch refused) |
| https://cloud.google.com/compute/gpus-pricing | 200, **redirects to** https://cloud.google.com/products/compute/pricing | 20251208: no snapshot (client timeout 5 s, retried once) / 20260309192606 / 20260601000333 / 20260601000333 | 37 (hand count of 38 rows) | digest changes only; rates not determined |
| https://aws.amazon.com/ec2/capacityblocks/pricing/ | 200 same URL | 20251224105824 / 20260227174016 / 20260611145518 / 20260911174601 | 41 (hand count of 46 rows) | digest changes only; oldest 20251224105824 https://web.archive.org/web/20251224105824/https://aws.amazon.com/ec2/capacityblocks/pricing/ and newest 20261202215625 https://web.archive.org/web/20261202215625/https://aws.amazon.com/ec2/capacityblocks/pricing/. Fetch refused; rates not determined |
| https://aws.amazon.com/ec2/pricing/on-demand/ | 200 same URL | 20251208185800 / 20260309021424 / 20260608234457 / 20260909003252 | more than 2 (1,306 rows; full tally not done) | digest changes only; oldest 20251201033900, newest 20261208044233. Fetch not attempted (the snapshot host refused every fetch in this run) |
| https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/ | 200 same URL | 20251218205941 / 20260307205252 / 20260610151338 / 20260909171451 | UNKNOWN: CDX refused (exit 7) on 3 attempts | not determined |
| https://aws.amazon.com/eks/pricing/ | 200 same URL | 20251127014616 / 20260306095447 / 20260629205709 / 20260911180859 | UNKNOWN: CDX refused (exit 7) on 3 attempts | not determined |
| https://cloud.google.com/kubernetes-engine/pricing | 200 same URL | 20260103071213 / 20260313211654 / 20260607210658 / 20260909042432 | more than 2 (132 rows; full tally not done) | digest changes only; oldest since 2025-12 20260103071213, newest 20261208001023. Fetch not attempted |
| https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/ | 200 same URL | 20251207231338 / 20260314233842 / 20260610151338 / 20260908050710 | more than 2 (99 rows; full tally not done) | digest changes only; oldest 20251207231338, newest 20261206192532. Fetch not attempted |
| https://www.docker.com/pricing/ | 200 same URL | 20251210050427 / 20260308004703 / 20260610032648 / 20260910080633 | more than 2 (row count not tallied) | digest changes only; oldest 20251202163917, newest 20261202202810. Fetch not attempted |

## Gaps and notes

- **CDX and snapshot fetches:** `web.archive.org` returned exit 7 for every snapshot fetch (AWS capacity blocks, oldest and newest, 3 attempts each) and for the CDX lists of modal, runpod, lambda, Azure VM, and EKS. Rate limiting (HTTP 429 from archive.org) hit several availability calls; each one was retried, and the results above are from the retries.
- **Digest counts** for CoreWeave (99 rows), GCP GPU (38 rows), and AWS capacity blocks (46 rows) were counted by hand. The first two are approximate; the AWS capacity-block count was checked more closely. "More than 2" means the list shows several different digests, which meets the brief's fetch condition; it does not give an exact count.
- **Redirects:** lambda.ai redirects to lambda.com. The GCP GPU page redirects to the products/compute/pricing page. The wiki's L14 entries should use the canonical URLs.
- **No rates were compared.** Every URL with a digest count of 2 or more still needs an oldest-versus-newest snapshot fetch to check H100 / H200 / B200 / A100 rates.

## Nothing checked on the snapshot fetch

No URL reached the rate-comparison step. These URLs lack a complete check:

- Partial (availability only; CDX refused): https://modal.com/pricing, https://www.runpod.io/pricing, https://lambda.ai/pricing, https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/, https://aws.amazon.com/eks/pricing/
- Partial (digest count, no fetch): all others in the table above
- Not checked: no URL had its rates read from a snapshot in this run

## Follow-ups (for a run with working archive.org access or a WebFetch tool)

1. Retry the CDX lists for modal, runpod, lambda, Azure VM, and EKS; then fetch oldest and newest snapshots where the digests differ.
2. Fetch the AWS capacity-block snapshots to check whether the rates render at all, since the page may load prices dynamically.
3. Tally exact distinct digests for AWS on-demand, GKE, AKS, and Docker, which were left as row counts.
