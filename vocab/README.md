# Vocabulary pilot: vendor billing words as signed, linked maps

A first test of the "outside vocabulary" idea on real data: every word AI vendors use on their pricing pages,
kept as one map per vendor, linked to our own meter concepts, and checked with
[mapsync](https://github.com/3x3xX3N0N/mapsync) (commit 65fd1c3, copied here as `mapsync.py`).

## What is here
| file | what |
|---|---|
| `maps/ai-stack/map.json` | our 96 billing meters from [../meters-glossary.md](../meters-glossary.md), each tagged with a SUMO class |
| `maps/<vendor>/map.json` | 70 vendor maps, 304 words: the word the vendor's pricing page uses, the products, the layer |
| `index.json`, `*/root.sig`, `allowed_signers` | Merkle roots per map, signed; the top root covers every map and the pinned SUMO list |
| `sumo/terms.txt` | the 9 SUMO classes used, each checked to exist in the ontologyportal/sumo `.kif` files |
| `build_maps.py` | builds the maps from the glossary (re-running it changes no byte) |
| `g1_vocab.py` | every check, plus a sabotage row per check that must go red ([g1.txt](g1.txt)) |
| `names.txt`, `concepts.txt` | mapsync's views: every vendor word -> meter link (all LINKED), and words grouped by SUMO class |
| `parse-report.json` | words linked to more than one meter, and 11 glossary cells the parser could not attribute |
| [PYA-AMBIGUOUS-LABELS.md](PYA-AMBIGUOUS-LABELS.md) | the 16 ambiguous labels of the Pick-Your-AI draft glossary, as used across the 17 layers |

## Rules (from mapsync)
- **Each source keeps its own map.** No merged super-map. A vendor's words stay in the vendor's map.
- **Same thing only by an explicit link.** A vendor word is the same as one of our meters only through `same_as`
  written on both sides (LINKED). Matching labels or matching SUMO classes never count as sameness.
- **Every check must be able to fail.** `g1_vocab.py` sabotages each one (changed word, unpinned SUMO class,
  unknown field, dropped word, one-sided link, planted ambiguous word, forged top root, edited glossary) and
  requires red.

## What this does NOT prove (read before relying on it)
- **The vendor maps are our reading of the vendors, not the vendors' own maps.** They are parsed from the glossary
  rows, which cite the product pages, which quote the pricing pages. They are signed with one pilot key, so the
  signatures prove "unchanged since we published", not "the vendor said so".
- **163 of 304 words are exactly attributed**; the rest are `attribution: group`: the glossary cell lists several
  words for several vendors together ("Cached input", "CACHE HIT" ... for OpenAI, Anthropic, DeepSeek ...), so the
  word is used by at least one of the listed vendors, not necessarily all.
- The top root needs an outside witness (a public timestamp) before it proves anything about time.

## Re-run
```
python3 build_maps.py                      # maps from ../meters-glossary.md (keeps salts; byte-identical if unchanged)
python3 mapsync.py sign maps/<v>/map.json KEY   # for each changed map (pilot key is not in the repo)
python3 mapsync.py index && python3 mapsync.py verify
python3 g1_vocab.py                        # every row as expected
python3 pya_labels.py                      # refresh PYA-AMBIGUOUS-LABELS.md
```
