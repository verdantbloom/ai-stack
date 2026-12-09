# Report: area-compute-s5 (2026-12-08)

## Pages written (wiki/ai-stack/products/)
lambda-cloud, runpod, modal (L14); nvidia-h100, nvidia-blackwell, amd-instinct, google-tpu, aws-trainium, apple-silicon, hbm, intel-gaudi (L16); optional: nvidia-rubin, dgx-spark. All 13 items done. Page length is near the lower end of the target for some pages (tables are dense).

## Sources that failed or were weak
- jedec.org: HTTP 403 (HBM JEDEC claims rest on Business Wire press copies seen via search snippets: SECONDARY).
- intel.com Gaudi product page: HTTP 403 (Gaudi specs from docs.habana.ai instead; TDP and process node unknown).
- Many claims marked SECONDARY come from search-result summaries, not full article reads: Lambda IPO/funding (TechCrunch), Trn3 GA (AWS What's New), Ironwood GA, MI455X timing, Apple M5 Pro/Max memory, Jaguar Shores, Crescent Island, HBM makers' HBM4 production.
- Modal pricing page and Lambda docs On-Demand page only partly read; AWS Trainium2 page fetched, its numbers read from the Trainium3 comparison table.

## Gaps
- Lambda: hypervisor and GPU passthrough unknown; IPO filing not confirmed (no S-1 found).
- RunPod: container runtime/sandbox tech unknown; no per-GPU prices recorded (the docs say prices are in the console).
- Modal: which products use gVisor vs microVM not stated; GPU Sandboxes not checked.
- H100/H200: HBM stack count and packaging not on pages read.
- Blackwell: per-GPU TDP and NVLink 5 label not on pages read; B200 per-GPU memory derived from DGX B200 total (1,440 GB / 8).
- AMD: MI325X not read; MI400 shipping date disputed in press.
- TPU: v5e not read; Ironwood GA date not found; process node/TDP not stated.
- Trainium: Trn1 and Inferentia specs not read; Trainium4 status only a vendor claim.
- Apple: M4 Max / M3 Ultra sizes not verified (page now shows M5 Max / M5 Ultra, up to 512 GB for M5 Ultra); Mac Studio M5 launch date unknown.
- Gaudi: TDP, process node unknown; Jaguar Shores memory generation and date unresolved.
- Rubin: NVIDIA regional pages disagree (19.2 vs 22 TB/s per GPU); no cloud availability date.

## Notes for the editor
- Link slugs used beyond the allowed list: none (only listed slugs plus nvidia-rubin/dgx-spark which I wrote). dgx-spark and nvidia-rubin are unlinked from other pages except where noted.
- The unlinked mention of "Core ML" and "Neuron SDK" are plain text because no page exists.

## Follow-ups
- Write a product page for AWS Neuron SDK (L12) and Intel Gaudi software.
- Read Lambda's Trust/security page and docs for isolation; check RunPod security page.
- Pull the JEDEC standards from jedec.org via a browser (403 to curl).
- Confirm Trn3 and Ironwood GA dates from primary announcements; add Trn1/Inferentia and TPU v5e.
- Check Modal's Sandboxes security page for gVisor vs microVM mapping.
