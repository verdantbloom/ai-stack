# Clerk brief: price-hardware-h1 (Haiku) - Wayback price history + URL checks

Mechanical work only. Do not edit any wiki page. Write only pricing/reports/price-hardware-h1.md (write it early,
extend it after each URL).

For each URL below:
1. Check it resolves: `curl -sL -o /dev/null -w "%{http_code} %{url_effective}" -A "Mozilla/5.0" <url>`
2. Run the Wayback CDX list:
   `curl -s "https://web.archive.org/cdx/search/cdx?url=<url>&from=20251201&output=json&fl=timestamp,digest&collapse=digest"`
   If that is empty, run `curl -s "https://archive.org/wayback/available?url=<url>&timestamp=<T>"` for
   T = 20251208, 20260308, 20260608, 20260908.
3. If there are several distinct digests, fetch the oldest snapshot from Dec 2025 (or nearest) and the newest one
   (`curl -sL "https://web.archive.org/web/<timestamp>/<url>"`, save nothing to the wiki) and compare the
   PRICE figures only (dollar amounts, per-hour rates, membership fees). Use python3 to extract lines with "$".
   Report: date | old value -> new value | snapshot URL. If prices did not change, write
   "no change found (Wayback checked <timestamps>)". Never invent a value.

URLs:
1. https://cloud.google.com/tpu/pricing
2. https://aws.amazon.com/ec2/instance-types/trn1/
3. https://aws.amazon.com/ec2/instance-types/trn2/
4. https://aws.amazon.com/ec2/capacityblocks/pricing/
5. https://www.nvidia.com/en-us/products/workstations/dgx-spark/
6. https://marketplace.nvidia.com/en-us/developer/dgx-spark/
7. https://www.apple.com/mac-studio/
8. https://www.apple.com/shop/buy-mac/mac-studio
9. https://lambda.ai/pricing
10. https://www.runpod.io/pricing
11. https://www.coreweave.com/pricing
12. https://cloud.google.com/compute/gpus-pricing
13. https://riscv.org/members/join/
14. https://www.khronos.org/members/
15. https://www.arm.com/products/licensing/arm-flexible-access

Report format: a table URL | HTTP status | snapshots (count, first, last) | distinct digests | price changes
(date | old -> new | snapshot URL) | notes. Keep it factual. Stop when all 15 are done or the budget is low.
