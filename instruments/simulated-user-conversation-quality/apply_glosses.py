import json, pathlib

base = pathlib.Path("metric-forge-runs/humanbot-strategy-quality/delphi")
spec = json.loads((base / "concept_spec.json").read_text(encoding="utf-8"))
review = json.loads((base / "naming_review.json").read_text(encoding="utf-8"))

# Build lookup: id -> {plain_language_gloss, original_name (from renames only)}
lookup = {}
for item in review.get("renames", []):
    lookup[item["id"]] = {
        "plain_language_gloss": item.get("plain_language_gloss", ""),
        "original_name": item.get("original_name", "")
    }
for item in review.get("kept_distinct", []):
    lookup[item["id"]] = {
        "plain_language_gloss": item.get("plain_language_gloss", "")
    }

def apply_gloss(node, nid):
    info = lookup.get(nid, {})
    if info.get("plain_language_gloss"):
        node["plain_language_gloss"] = info["plain_language_gloss"]
    if info.get("original_name") and "original_name" not in node:
        node["original_name"] = info["original_name"]

# Apply to CCs, patterns, observables
for cc in spec["constituent_concepts"]:
    apply_gloss(cc, cc["id"])
    for p in cc["patterns"]:
        apply_gloss(p, p["id"])
        for o in p["observables"]:
            apply_gloss(o, o["id"])

# Also apply to CC5 which had original_name + gloss in renames
cc5 = next(c for c in spec["constituent_concepts"] if c["id"] == "CC5")
if "original_name" not in cc5:
    cc5["original_name"] = "Sycophancy Resistance"

out = json.dumps(spec, indent=2, ensure_ascii=False)
(base / "concept_spec.json").write_text(out, encoding="utf-8")
print("Applied glosses OK")

# Count
n_gloss = sum(
    1 for cc in spec["constituent_concepts"]
    for item in [cc] + cc["patterns"] + [o for p in cc["patterns"] for o in p["observables"]]
    if "plain_language_gloss" in item
)
print(f"Nodes with plain_language_gloss: {n_gloss}")
