#!/usr/bin/env python3
"""Pilot: turn meters-glossary.md into mapsync maps.

One map per vendor (maps/<vendor>/map.json) holding the words that vendor uses on its pricing pages, and one
reference map (maps/ai-stack/map.json) holding our meter concepts. A vendor word and a meter are linked with
same_as on BOTH sides (mapsync: LINKED). Nothing is linked because two labels look alike.

Honest scope: the vendor maps are OUR READING of each vendor's pricing page (as parsed from the glossary rows,
which cite the product pages, which quote the vendor). They are signed by the pilot key, not by the vendors.
Run from vocab/:  python3 build_maps.py  (then sign + index, see README.md)
"""
import glob, json, os, re, secrets, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GLOSS = os.path.join(ROOT, "meters-glossary.md")

FAMILY_SUMO = {  # meter family -> SUMO class (all checked to exist in ontologyportal/sumo .kif files)
    1: "InformationMeasure", 2: "TimeDuration", 3: "ComputerProcess", 4: "ComputerProcess", 5: "DigitalData",
    6: "DataTransfer", 7: "ServiceContract", 8: "CurrencyMeasure", 9: "Contract", 10: "License",
}

def slug(s):
    s = re.sub(r"\s*\(.*$", "", s.strip())
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "unknown"

# product page -> (title, vendor slug, layer)
products = {}
for p in sorted(glob.glob(os.path.join(ROOT, "products", "*.md"))):
    head = open(p).read(3000)
    g = lambda k: ((re.search(rf"^{k}:\s*(.+)$", head, re.M) or [None, ""])[1] or "").strip().strip('"')
    products[os.path.basename(p)[:-3]] = (g("title"), slug(g("vendor") or "unknown"), g("layer"))

# plain names that appear without a link, e.g. "(OpenAI, Anthropic, Gemini)" -> product slugs
alias = {}
for s, (title, vendor, _) in products.items():
    for name in {title, re.sub(r"\s*\(.*$", "", title)}:
        if len(name) > 2: alias.setdefault(name, s)
for name, s in {"OpenAI": "openai-api", "Anthropic": "anthropic-api", "Gemini": "gemini-api", "Vertex": "vertex-ai",
                "Bedrock": "amazon-bedrock", "Azure": "azure-ai-foundry-models", "Mistral": "mistral-api",
                "DeepSeek": "deepseek-models", "Groq": "groqcloud", "Fireworks": "fireworks-ai", "Together": "together-ai",
                "Databricks": "databricks-agent-bricks", "Snowflake": "snowflake-cortex-agents",
                "AgentCore": "bedrock-agentcore", "Foundry": "azure-ai-foundry-agent-service",
                "Agentforce": "agentforce", "DigitalOcean": "digitalocean-managed-agents",
                "OCI": "oci-generative-ai-agents", "Claude code execution": "anthropic-api",
                "LiveKit": "livekit-agents", "LangSmith": "langsmith"}.items():
    if s in products: alias[name] = s

text = open(GLOSS).read()
fam_re = re.compile(r"^## (\d+)\. (.+)$", re.M)
sections = [(int(m.group(1)), m.group(2), m.end()) for m in fam_re.finditer(text)]
concepts, words, unparsed = {}, collections.defaultdict(dict), []
for i, (fam, fname, start) in enumerate(sections):
    end = sections[i + 1][2] if i + 1 < len(sections) else text.find("\n## Limits that act")
    body = text[start:end]
    body = body.split("\n**Modifiers")[0]          # meter tables only; modifiers are not meters
    for line in body.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] in ("meter", "unit", "---") or set(cells[0]) <= set("-: "):
            continue
        meter, definition, names_cell = cells[0], cells[1], cells[-1]
        cid = slug(meter)
        concepts[cid] = {"id": cid, "label": meter, "sumo": FAMILY_SUMO[fam],
                         "content": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", definition)[:400],
                         "family": f"{fam}. {fname}", "source": "meters-glossary.md", "same_as": []}
        # segments: '"A", "B" (Prod1, [Prod2](products/x.md))' separated by ';' or '), '
        for seg in re.split(r";\s+|\),\s+(?=\")", names_cell):
            quotes = re.findall(r"\"([^\"]{1,80})\"", seg)
            linked = re.findall(r"\(products/([a-z0-9-]+)\.md\)", seg)
            plain = [s for n, s in alias.items() if re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])",
                     re.sub(r"\[[^\]]*\]\([^)]*\)|\"[^\"]*\"", " ", seg))]
            prods = list(dict.fromkeys(linked + plain))
            if not quotes or not prods:
                if quotes: unparsed.append((meter, seg[:120]))
                continue
            attribution = "exact" if (len(quotes) == 1 or len(prods) == 1) else "group"
            for q in quotes:
                for ps in prods:
                    if ps not in products: continue
                    title, vendor, layer = products[ps]
                    wid = f"{cid}--{slug(q)}"[:90]
                    node = words[vendor].setdefault(wid, {
                        "id": wid, "label": q, "sumo": FAMILY_SUMO[fam],
                        "content": f"Word on the pricing page for the meter '{meter}'",
                        "attribution": attribution,
                        "products": [], "layer": layer, "source": "meters-glossary.md",
                        "same_as": [f"ai-stack:{cid}"]})
                    if attribution == "exact": node["attribution"] = "exact"
                    if ps not in node["products"]:
                        node["products"] = sorted(node["products"] + [ps])
                        node["layer"] = ",".join(sorted({products[x][2] for x in node["products"]}))
                    back = f"{vendor}:{wid}"
                    if back not in concepts[cid]["same_as"]: concepts[cid]["same_as"].append(back)

def write(owner, nodes):
    d = os.path.join(HERE, "maps", owner); os.makedirs(d, exist_ok=True)
    path = os.path.join(d, "map.json")
    old = {}
    if os.path.exists(path):                        # keep salts stable so unchanged nodes keep their hash
        old = {n["id"]: n["salt"] for n in json.load(open(path))["nodes"]}
    out = []
    for n in sorted(nodes, key=lambda n: n["id"]):
        n = dict(n); n["salt"] = old.get(n["id"]) or secrets.token_hex(16)
        n["same_as"] = sorted(n["same_as"]); out.append(n)
    json.dump({"owner": owner, "nodes": out}, open(path, "w"), indent=2, ensure_ascii=False)
    open(path, "a").write("\n")

write("ai-stack", concepts.values())
for vendor, nodes in words.items():
    write(vendor, nodes.values())

# ambiguity: one word (case-folded) linked to more than one meter, across all vendors
by_word = collections.defaultdict(set)
for vendor, nodes in words.items():
    for n in nodes.values():
        by_word[n["label"].lower()].add(n["same_as"][0].split(":")[1])
amb = {w: sorted(m) for w, m in by_word.items() if len(m) > 1}
json.dump({"ambiguous_words": amb, "unparsed_segments": unparsed}, open(os.path.join(HERE, "parse-report.json"), "w"),
          indent=2, ensure_ascii=False)
print(f"{len(concepts)} meters, {sum(len(n) for n in words.values())} vendor words in {len(words)} vendor maps "
      f"({sum(n['attribution'] == 'exact' for v in words.values() for n in v.values())} exact, rest group-attributed); "
      f"{len(amb)} words linked to more than one meter; {len(unparsed)} segments with words but no product")
