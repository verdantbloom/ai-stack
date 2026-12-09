# Page formats (markdown, wikilinks as [[ai-stack/products/vllm|vLLM]])

## Product page: wiki/ai-stack/products/<kebab-name>.md
```
---
title: vLLM
layer: L8
also_layers: []
role: inference-server
operated_by: self-hosted
license: open-source (Apache-2.0)
maturity: GA
vendor: vllm-project
---
# vLLM
One-paragraph plain description: what it is, who uses it, what it is not.

## Where it sits
- Layer: [[ai-stack/layers/l8-inference-server|L8 Inference server]]
- Runs on: [[...]] (lower layers)   - Deploys to: [[...]]   - Speaks: [[...]]   - Alternatives (same layer): [[...]]

## Capabilities
| capability | detail | evidence | source |
(evidence = VERIFIED / SECONDARY / MARKETING / UNVERIFIED; source = URL + access date)

## Limits and gotchas
## Run it locally? (yes/no/how, one short paragraph)
## Sources
```

## Layer page: wiki/ai-stack/layers/l<N>-<slug>.md
Definition (what belongs, what does not, boundary tests), the sub-kinds, a comparison table of the products on
this layer (one row each, linked, same columns), what it depends on below and serves above, open questions.

## Vendor page: wiki/ai-stack/vendors/<vendor>.md
The vendor's products grouped by layer, with links. No capability claims that aren't on the product pages.

## Compare page: wiki/ai-stack/compare/<topic>.md
Same-layer comparisons only (e.g. managed-agent-platforms, agent-sdks, inference-servers).
