#!/usr/bin/env python3
"""Static safety check: valid JSON, every referenced texture/model/blockstate/loot/recipe/tag/worldgen file exists."""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RES = os.path.join(ROOT, "src", "main", "resources")
JAVA = os.path.join(ROOT, "src", "main", "java")
NS = "crystalvoid"
errors = []

def err(msg): errors.append(msg)

# 1. every json parses
jsons = {}
for dp, _, fs in os.walk(RES):
    for f in fs:
        p = os.path.join(dp, f)
        if f.endswith(".json") or f.endswith(".mcmeta"):
            try:
                with open(p, encoding="utf-8") as fh:
                    jsons[os.path.relpath(p, RES).replace(os.sep, "/")] = json.load(fh)
            except Exception as e:
                err(f"invalid JSON {p}: {e}")

def exists(rel): return os.path.exists(os.path.join(RES, rel))
def strip(ref): return ref.split(":", 1)[1] if ":" in ref else ref
def is_mod(ref): return ref.startswith(NS + ":")

# 2. registered names from Java
blocks, items = [], []
src = open(os.path.join(JAVA, "dev/crystalvoid/block/ModBlocks.java"), encoding="utf-8").read()
blocks = re.findall(r'register\("([a-z_]+)"', src)
block_items = [b for b in blocks if b != "void_portal"]
isrc = open(os.path.join(JAVA, "dev/crystalvoid/item/ModItems.java"), encoding="utf-8").read()
plain_items = re.findall(r'register\("([a-z_]+)"', isrc)
all_items = block_items + plain_items
esrc = open(os.path.join(JAVA, "dev/crystalvoid/entity/ModEntities.java"), encoding="utf-8").read()
entities = re.findall(r'Crystalvoid\.id\("([a-z_]+)"\)', esrc)

lang = jsons.get(f"assets/{NS}/lang/en_us.json", {})
for b in blocks:
    if not exists(f"assets/{NS}/blockstates/{b}.json"): err(f"missing blockstate {b}")
    if f"block.{NS}.{b}" not in lang: err(f"missing lang block.{NS}.{b}")
for i in all_items:
    if not exists(f"assets/{NS}/items/{i}.json"): err(f"missing item definition {i}")
    if f"item.{NS}.{i}" not in lang: err(f"missing lang item.{NS}.{i}")
for e in entities:
    if f"entity.{NS}.{e}" not in lang: err(f"missing lang entity.{e}")
    if not exists(f"data/{NS}/loot_table/entities/{e}.json"): err(f"missing entity loot table {e}")
for b in block_items + ["void_portal"]:
    if b != "void_portal" and not exists(f"data/{NS}/loot_table/blocks/{b}.json"): err(f"missing block loot table {b}")
if not exists(f"assets/{NS}/textures/entity/purple_silverfish.png"): err("missing silverfish texture")

# 3. blockstates -> models -> textures / parents
def check_model(ref, where):
    if not is_mod(ref):
        return
    rel = f"assets/{NS}/models/{strip(ref)}.json"
    if not exists(rel): err(f"{where}: missing model {ref}"); return
    m = jsons[rel]
    for t in m.get("textures", {}).values():
        if is_mod(t) and not exists(f"assets/{NS}/textures/{strip(t)}.png"): err(f"{rel}: missing texture {t}")
    p = m.get("parent")
    if p and is_mod(p): check_model(p, rel)

for rel, data in jsons.items():
    if rel.startswith(f"assets/{NS}/blockstates/"):
        for v in data.get("variants", {}).values():
            for vv in (v if isinstance(v, list) else [v]): check_model(vv["model"], rel)
    if rel.startswith(f"assets/{NS}/items/"):
        check_model(data["model"]["model"], rel)

# 4. every item/block id mentioned in loot tables, recipes, tags, worldgen exists
known = set(f"{NS}:{x}" for x in blocks + all_items)
def walk(o, rel):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("name", "id", "block", "Name") and isinstance(v, str) and is_mod(v) and v not in known:
                err(f"{rel}: unknown id {v}")
            walk(v, rel)
    elif isinstance(o, list):
        for v in o: walk(v, rel)
    elif isinstance(o, str) and is_mod(o) and rel.startswith(f"data/{NS}/recipe") and o not in known:
        err(f"{rel}: unknown ingredient {o}")
for rel, data in jsons.items():
    if rel.startswith("data/"): walk(data, rel)
for rel, data in jsons.items():
    if "/tags/" in rel:
        for v in data["values"]:
            if v not in known: err(f"{rel}: unknown tag entry {v}")

# 5. worldgen graph
def need(path, why):
    if not exists(path): err(f"{why}: missing {path}")
dim = jsons[f"data/{NS}/dimension/crystalvoid.json"]
need(f"data/{NS}/dimension_type/{strip(dim['type'])}.json", "dimension type")
need(f"data/{NS}/worldgen/noise_settings/{strip(dim['generator']['settings'])}.json", "noise settings")
need(f"data/{NS}/worldgen/biome/{strip(dim['generator']['biome_source']['biome'])}.json", "biome")
biome = jsons[f"data/{NS}/worldgen/biome/void_forest.json"]
if len(biome["features"]) != 11: err("biome must have 11 feature steps")
for step in biome["features"]:
    for f in step: need(f"data/{NS}/worldgen/placed_feature/{strip(f)}.json", "biome feature")
for sp in biome["spawners"]["monster"]:
    if strip(sp["type"]) not in entities: err("unknown spawner entity " + sp["type"])
for rel, data in jsons.items():
    if "/worldgen/placed_feature/" in rel: need(f"data/{NS}/worldgen/configured_feature/{strip(data['feature'])}.json", rel)
ns = json.dumps(jsons[f"data/{NS}/worldgen/noise_settings/crystalvoid.json"])
for n in set(re.findall(r'"noise": "' + NS + r':([a-z_]+)"', ns)): need(f"data/{NS}/worldgen/noise/{n}.json", "noise")
mc = jsons["fabric.mod.json"]
for ep in mc["entrypoints"].values():
    for cls in ep:
        if not os.path.exists(os.path.join(JAVA, cls.replace(".", "/") + ".java")): err("missing entrypoint class " + cls)

if errors:
    print("VALIDATION FAILED")
    for e in errors: print(" -", e)
    sys.exit(1)
print(f"Validation OK: {len(jsons)} JSON files, {len(blocks)} blocks, {len(all_items)} items, {len(entities)} entity.")
