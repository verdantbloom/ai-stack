# Clerk brief: price-compute-h1 (Haiku) - Wayback price-history check, L14 GPU cloud pricing pages

Your agent name: price-compute-h1. Write ONLY pricing/reports/price-compute-h1.md. Do NOT edit any wiki page.
Mechanical work only. Do not guess anything.

For each URL below:
1. Run (one plain curl per Bash call) the availability API at four timestamps:
   curl -s "https://archive.org/wayback/available?url=<URL>&timestamp=20251208"   (and 20260308, 20260608, 20260908)
   and record the closest snapshot timestamp + URL for each.
2. Run the CDX list: curl -s "https://web.archive.org/cdx/search/cdx?url=<URL>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"
   and record how many distinct digests there are and their timestamps.
3. If there are 2+ distinct digests, fetch the OLDEST snapshot since 2025-12 and the NEWEST snapshot
   (https://web.archive.org/web/<timestamp>/<URL>) with WebFetch and ask for the H100 / H200 / B200 / A100 per-hour
   prices (or, for non-GPU pages, the headline rates: control-plane $/hour, egress $/GB, seat $/month). Report each
   difference as: date | old value -> new value | snapshot URLs. If the rates are the same, say "same rates".
   If a snapshot does not render rates (dynamic page), say "rates not in snapshot".
4. Check the live URL resolves: curl -sL -o /dev/null -w "%{http_code} %{url_effective}" -A "Mozilla/5.0" <URL>

URLs:
- https://modal.com/pricing
- https://www.runpod.io/pricing
- https://lambda.ai/pricing
- https://www.coreweave.com/pricing
- https://cloud.google.com/compute/gpus-pricing
- https://aws.amazon.com/ec2/capacityblocks/pricing/
- https://aws.amazon.com/ec2/pricing/on-demand/
- https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/
- https://aws.amazon.com/eks/pricing/
- https://cloud.google.com/kubernetes-engine/pricing
- https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/
- https://www.docker.com/pricing/

Report format (write the file after the first 3 URLs, then extend):
| URL | live status | snapshots (20251208 / 20260308 / 20260608 / 20260908 closest) | distinct digests since 2025-12 | changes found (date | old -> new | snapshot URL) |
End with a list of URLs where nothing could be checked. Your final reply = the report text.
