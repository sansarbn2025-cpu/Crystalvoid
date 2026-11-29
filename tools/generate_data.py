#!/usr/bin/env python3
"""Generates every JSON resource/data file of Crystalvoid. Already run; the output is committed."""
import json, os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "main", "resources")
NS = "crystalvoid"

def w(path, data):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")

def A(p, d): w(f"assets/{NS}/{p}", d)
def D(p, d): w(f"data/{NS}/{p}", d)
def rgb(r, g, b): return (r << 16) | (g << 8) | b

# ------------------------------------------------------------------ names
NAMES = {
    "void_stone": "Void Stone", "void_soil": "Void Soil", "void_grass": "Void Grass",
    "void_crystal_ore": "Void Crystal Ore", "void_log": "Void Log", "void_planks": "Void Planks",
    "void_leaves": "Void Leaves", "void_sapling": "Void Sapling",
    "void_crystal_frame": "Void Crystal Frame",
}
w("fabric.mod.json", {
    "schemaVersion": 1, "id": NS, "version": "${version}", "name": "Crystalvoid",
    "description": "A new purple-blue dimension: Void Crystal Ore, Void Trees, Purple Silverfish and a buildable portal.",
    "authors": ["Crystalvoid"], "license": "MIT", "icon": f"assets/{NS}/icon.png", "environment": "*",
    "entrypoints": {"main": ["dev.crystalvoid.Crystalvoid"], "client": ["dev.crystalvoid.client.CrystalvoidClient"]},
    "depends": {"fabricloader": ">=0.16.9", "minecraft": "~1.21.4", "java": ">=21", "fabric-api": "*"},
})

lang = {"itemGroup.crystalvoid": "Crystalvoid", "block.crystalvoid.void_portal": "Crystalvoid Portal",
        "item.crystalvoid.void_crystal": "Void Crystal",
        "item.crystalvoid.purple_silverfish_spawn_egg": "Purple Silverfish Spawn Egg",
        "entity.crystalvoid.purple_silverfish": "Purple Silverfish"}
for k, v in NAMES.items():
    lang[f"block.{NS}.{k}"] = v
    lang[f"item.{NS}.{k}"] = v
A("lang/en_us.json", lang)

# ------------------------------------------------------------------ blockstates / models / items
def cube_all(name):
    A(f"blockstates/{name}.json", {"variants": {"": {"model": f"{NS}:block/{name}"}}})
    A(f"models/block/{name}.json", {"parent": "minecraft:block/cube_all", "textures": {"all": f"{NS}:block/{name}"}})

for n in ("void_stone", "void_soil", "void_crystal_ore", "void_planks", "void_crystal_frame"):
    cube_all(n)

A("blockstates/void_leaves.json", {"variants": {"": {"model": f"{NS}:block/void_leaves"}}})
A("models/block/void_leaves.json", {"parent": "minecraft:block/leaves", "textures": {"all": f"{NS}:block/void_leaves"}})

A("blockstates/void_grass.json", {"variants": {"": {"model": f"{NS}:block/void_grass"}}})
A("models/block/void_grass.json", {"parent": "minecraft:block/cube_bottom_top", "textures": {
    "top": f"{NS}:block/void_grass_top", "side": f"{NS}:block/void_grass_side", "bottom": f"{NS}:block/void_soil"}})

A("blockstates/void_log.json", {"variants": {
    "axis=y": {"model": f"{NS}:block/void_log"},
    "axis=z": {"model": f"{NS}:block/void_log_horizontal", "x": 90},
    "axis=x": {"model": f"{NS}:block/void_log_horizontal", "x": 90, "y": 90}}})
A("models/block/void_log.json", {"parent": "minecraft:block/cube_column", "textures": {
    "end": f"{NS}:block/void_log_top", "side": f"{NS}:block/void_log"}})
A("models/block/void_log_horizontal.json", {"parent": "minecraft:block/cube_column_horizontal", "textures": {
    "end": f"{NS}:block/void_log_top", "side": f"{NS}:block/void_log"}})

A("blockstates/void_sapling.json", {"variants": {"": {"model": f"{NS}:block/void_sapling"}}})
A("models/block/void_sapling.json", {"parent": "minecraft:block/cross", "textures": {"cross": f"{NS}:block/void_sapling"}})

A("blockstates/void_portal.json", {"variants": {
    "axis=x": {"model": f"{NS}:block/void_portal_x"}, "axis=z": {"model": f"{NS}:block/void_portal_z"}}})
tex = {"portal": f"{NS}:block/void_portal", "particle": f"{NS}:block/void_portal"}
A("models/block/void_portal_x.json", {"textures": tex, "elements": [{
    "from": [0, 0, 6], "to": [16, 16, 10], "shade": False, "faces": {
        "north": {"uv": [0, 0, 16, 16], "texture": "#portal"}, "south": {"uv": [0, 0, 16, 16], "texture": "#portal"}}}]})
A("models/block/void_portal_z.json", {"textures": tex, "elements": [{
    "from": [6, 0, 0], "to": [10, 16, 16], "shade": False, "faces": {
        "east": {"uv": [0, 0, 16, 16], "texture": "#portal"}, "west": {"uv": [0, 0, 16, 16], "texture": "#portal"}}}]})
w(f"assets/{NS}/textures/block/void_portal.png.mcmeta", {"animation": {"frametime": 2, "interpolate": True}})

def item_def(name, model):
    A(f"items/{name}.json", {"model": {"type": "minecraft:model", "model": model}})

for n in NAMES:
    item_def(n, f"{NS}:block/{n}")
A("items/void_sapling.json", {"model": {"type": "minecraft:model", "model": f"{NS}:item/void_sapling"}})
A("models/item/void_sapling.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:block/void_sapling"}})
item_def("void_crystal", f"{NS}:item/void_crystal")
A("models/item/void_crystal.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/void_crystal"}})
A("items/purple_silverfish_spawn_egg.json", {"model": {
    "type": "minecraft:model", "model": "minecraft:item/template_spawn_egg",
    "tints": [{"type": "minecraft:constant", "value": rgb(123, 47, 190)}, {"type": "minecraft:constant", "value": rgb(40, 20, 96)}]}})

# ------------------------------------------------------------------ loot tables
def survives(): return [{"condition": "minecraft:survives_explosion"}]
def self_drop(name, item=None):
    D(f"loot_table/blocks/{name}.json", {"type": "minecraft:block", "pools": [{
        "rolls": 1.0, "bonus_rolls": 0.0, "conditions": survives(),
        "entries": [{"type": "minecraft:item", "name": f"{NS}:{item or name}"}]}]})

for n in ("void_stone", "void_soil", "void_log", "void_planks", "void_crystal_frame", "void_sapling"):
    self_drop(n)

SILK = {"condition": "minecraft:match_tool", "predicate": {"predicates": {
    "minecraft:enchantments": [{"enchantments": "minecraft:silk_touch", "levels": {"min": 1}}]}}}
SHEARS = {"condition": "minecraft:match_tool", "predicate": {"items": "minecraft:shears"}}

D("loot_table/blocks/void_grass.json", {"type": "minecraft:block", "pools": [{
    "rolls": 1.0, "bonus_rolls": 0.0, "entries": [{"type": "minecraft:alternatives", "children": [
        {"type": "minecraft:item", "conditions": [SILK], "name": f"{NS}:void_grass"},
        {"type": "minecraft:item", "conditions": survives(), "name": f"{NS}:void_soil"}]}]}]})

D("loot_table/blocks/void_crystal_ore.json", {"type": "minecraft:block", "pools": [{
    "rolls": 1.0, "bonus_rolls": 0.0, "entries": [{"type": "minecraft:alternatives", "children": [
        {"type": "minecraft:item", "conditions": [SILK], "name": f"{NS}:void_crystal_ore"},
        {"type": "minecraft:item", "functions": [
            {"function": "minecraft:apply_bonus", "enchantment": "minecraft:fortune", "formula": "minecraft:ore_drops"},
            {"function": "minecraft:explosion_decay"}], "name": f"{NS}:void_crystal"}]}]}]})

shears_or_silk = {"condition": "minecraft:any_of", "terms": [SHEARS, SILK]}
D("loot_table/blocks/void_leaves.json", {"type": "minecraft:block", "pools": [
    {"rolls": 1.0, "bonus_rolls": 0.0, "entries": [{"type": "minecraft:alternatives", "children": [
        {"type": "minecraft:item", "conditions": [shears_or_silk], "name": f"{NS}:void_leaves"},
        {"type": "minecraft:item", "conditions": survives() + [{
            "condition": "minecraft:table_bonus", "enchantment": "minecraft:fortune",
            "chances": [0.05, 0.0625, 0.083333336, 0.1]}], "name": f"{NS}:void_sapling"}]}]},
    {"rolls": 1.0, "bonus_rolls": 0.0,
     "conditions": [{"condition": "minecraft:inverted", "term": shears_or_silk}],
     "entries": [{"type": "minecraft:item", "conditions": [{
         "condition": "minecraft:table_bonus", "enchantment": "minecraft:fortune",
         "chances": [0.02, 0.022222223, 0.025, 0.033333335, 0.1]}], "functions": [
         {"function": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": 1.0, "max": 2.0}, "add": False},
         {"function": "minecraft:explosion_decay"}], "name": "minecraft:stick"}]}]})

D("loot_table/entities/purple_silverfish.json", {"type": "minecraft:entity", "pools": [{
    "rolls": 1.0, "bonus_rolls": 0.0,
    "conditions": [{"condition": "minecraft:killed_by_player"}],
    "entries": [{"type": "minecraft:item", "functions": [
        {"function": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": 0.0, "max": 1.0}, "add": False},
        {"function": "minecraft:enchanted_count_increase", "enchantment": "minecraft:looting",
         "count": {"type": "minecraft:uniform", "min": 0.0, "max": 1.0}}], "name": f"{NS}:void_crystal"}]}]})

# ------------------------------------------------------------------ recipes
D("recipe/void_planks.json", {"type": "minecraft:crafting_shapeless", "category": "building", "group": "planks",
                              "ingredients": [f"{NS}:void_log"], "result": {"id": f"{NS}:void_planks", "count": 4}})
D("recipe/void_crystal_frame.json", {"type": "minecraft:crafting_shaped", "category": "misc",
                                     "pattern": ["CS", "SC"], "key": {"C": f"{NS}:void_crystal", "S": f"{NS}:void_stone"},
                                     "result": {"id": f"{NS}:void_crystal_frame", "count": 4}})
for kind, t in (("smelting", 200), ("blasting", 100)):
    D(f"recipe/void_crystal_from_ore_{kind}.json", {"type": f"minecraft:{kind}", "category": "misc",
                                                   "ingredient": f"{NS}:void_crystal_ore",
                                                   "result": {"id": f"{NS}:void_crystal"}, "experience": 1.0, "cookingtime": t})

# ------------------------------------------------------------------ tags
def tag(kind, ns, name, values):
    w(f"data/{ns}/tags/{kind}/{name}.json", {"replace": False, "values": [f"{NS}:{v}" for v in values]})

tag("block", "minecraft", "mineable/pickaxe", ["void_stone", "void_crystal_ore", "void_crystal_frame"])
tag("block", "minecraft", "mineable/shovel", ["void_soil", "void_grass"])
tag("block", "minecraft", "mineable/axe", ["void_log", "void_planks"])
tag("block", "minecraft", "mineable/hoe", ["void_leaves"])
tag("block", "minecraft", "needs_iron_tool", ["void_crystal_ore"])
tag("block", "minecraft", "logs", ["void_log"])
tag("block", "minecraft", "logs_that_burn", ["void_log"])
tag("block", "minecraft", "planks", ["void_planks"])
tag("block", "minecraft", "leaves", ["void_leaves"])
tag("block", "minecraft", "saplings", ["void_sapling"])
tag("block", "minecraft", "dirt", ["void_soil", "void_grass"])
for t in ("logs", "logs_that_burn", "planks", "leaves", "saplings"):
    tag("item", "minecraft", t, {"logs": ["void_log"], "logs_that_burn": ["void_log"], "planks": ["void_planks"],
                                 "leaves": ["void_leaves"], "saplings": ["void_sapling"]}[t])

# ------------------------------------------------------------------ worldgen: noise, density, settings
D("worldgen/noise/terrain.json", {"firstOctave": -7, "amplitudes": [1.0, 0.6, 0.3, 0.15]})

def noise(scale): return {"type": "minecraft:noise", "noise": f"{NS}:terrain", "xz_scale": scale, "y_scale": 0.0}
def mul(a, b): return {"type": "minecraft:mul", "argument1": a, "argument2": b}
def add(a, b): return {"type": "minecraft:add", "argument1": a, "argument2": b}
gradient = {"type": "minecraft:y_clamped_gradient", "from_y": -64, "to_y": 128, "from_value": 1.5, "to_value": -1.27}
terrain = add(gradient, add(mul(noise(1.0), 0.30), mul(noise(5.0), 0.05)))

def zero(): return 0.0
def sfc_block(name, props=None):
    s = {"Name": name}
    if props: s["Properties"] = props
    return {"type": "minecraft:block", "result_state": s}

floor_surface = {"type": "minecraft:stone_depth", "offset": 0, "surface_type": "floor",
                 "add_surface_depth": False, "secondary_depth_range": 0}
floor_depth = {"type": "minecraft:stone_depth", "offset": 0, "surface_type": "floor",
               "add_surface_depth": True, "secondary_depth_range": 0}
surface_rule = {"type": "minecraft:sequence", "sequence": [
    {"type": "minecraft:condition", "if_true": {
        "type": "minecraft:vertical_gradient", "random_name": "minecraft:bedrock_floor",
        "true_at_and_below": {"above_bottom": 0}, "false_at_and_above": {"above_bottom": 5}},
     "then_run": sfc_block("minecraft:bedrock")},
    {"type": "minecraft:condition", "if_true": floor_surface, "then_run": {"type": "minecraft:sequence", "sequence": [
        {"type": "minecraft:condition", "if_true": {"type": "minecraft:water", "offset": 0,
                                                    "surface_depth_multiplier": 0, "add_stone_depth": False},
         "then_run": sfc_block(f"{NS}:void_grass")},
        sfc_block(f"{NS}:void_soil")]}},
    {"type": "minecraft:condition", "if_true": floor_depth, "then_run": sfc_block(f"{NS}:void_soil")},
]}
D("worldgen/noise_settings/crystalvoid.json", {
    "sea_level": 24, "disable_mob_generation": False, "aquifers_enabled": False, "ore_veins_enabled": False,
    "legacy_random_source": False,
    "default_block": {"Name": f"{NS}:void_stone"},
    "default_fluid": {"Name": "minecraft:water", "Properties": {"level": "0"}},
    "noise": {"min_y": -64, "height": 192, "size_horizontal": 1, "size_vertical": 2},
    "noise_router": {
        "barrier": zero(), "fluid_level_floodedness": zero(), "fluid_level_spread": zero(), "lava": zero(),
        "temperature": zero(), "vegetation": zero(), "continents": zero(), "erosion": zero(), "depth": zero(),
        "ridges": zero(), "initial_density_without_jaggedness": terrain,
        "final_density": {"type": "minecraft:interpolated", "argument": terrain},
        "vein_toggle": zero(), "vein_ridged": zero(), "vein_gap": zero()},
    "spawn_target": [], "surface_rule": surface_rule})

# ------------------------------------------------------------------ dimension type + dimension
D("dimension_type/crystalvoid.json", {
    "ultrawarm": False, "natural": True, "coordinate_scale": 1.0, "has_skylight": True, "has_ceiling": False,
    "ambient_light": 0.1, "monster_spawn_light_level": 7, "monster_spawn_block_light_limit": 0,
    "piglin_safe": False, "bed_works": False, "respawn_anchor_works": False, "has_raids": False,
    "logical_height": 192, "min_y": -64, "height": 192,
    "infiniburn": "#minecraft:infiniburn_overworld", "effects": "minecraft:overworld"})
D("dimension/crystalvoid.json", {
    "type": f"{NS}:crystalvoid",
    "generator": {"type": "minecraft:noise", "settings": f"{NS}:crystalvoid",
                  "biome_source": {"type": "minecraft:fixed", "biome": f"{NS}:void_forest"}}})

# ------------------------------------------------------------------ biome
no_spawns = []
D("worldgen/biome/void_forest.json", {
    "has_precipitation": False, "temperature": 0.5, "downfall": 0.4,
    "effects": {"sky_color": rgb(122, 91, 255), "fog_color": rgb(166, 139, 255),
                "water_color": rgb(75, 123, 255), "water_fog_color": rgb(42, 42, 122)},
    "spawners": {
        "monster": [{"type": f"{NS}:purple_silverfish", "weight": 100, "minCount": 2, "maxCount": 4}],
        "creature": [], "ambient": [], "axolotls": [], "underground_water_creature": [],
        "water_creature": [], "water_ambient": [], "misc": []},
    "spawn_costs": {}, "carvers": [],
    "features": [[], [], [], [], [], [], [f"{NS}:void_crystal_ore"], [], [], [f"{NS}:void_tree"], []]})

# ------------------------------------------------------------------ configured + placed features
def ore_cfg(size, targets):
    return {"type": "minecraft:ore", "config": {"size": size, "discard_chance_on_air_exposure": 0.0, "targets": targets}}

D("worldgen/configured_feature/void_crystal_ore.json", ore_cfg(8, [{
    "target": {"predicate_type": "minecraft:block_match", "block": f"{NS}:void_stone"},
    "state": {"Name": f"{NS}:void_crystal_ore"}}]))
D("worldgen/placed_feature/void_crystal_ore.json", {"feature": f"{NS}:void_crystal_ore", "placement": [
    {"type": "minecraft:count", "count": 14}, {"type": "minecraft:in_square"},
    {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform",
                                                  "min_inclusive": {"absolute": -60}, "max_inclusive": {"absolute": 70}}},
    {"type": "minecraft:biome"}]})

D("worldgen/configured_feature/void_crystal_ore_overworld.json", ore_cfg(4, [
    {"target": {"predicate_type": "minecraft:tag_match", "tag": "minecraft:stone_ore_replaceables"},
     "state": {"Name": f"{NS}:void_crystal_ore"}},
    {"target": {"predicate_type": "minecraft:tag_match", "tag": "minecraft:deepslate_ore_replaceables"},
     "state": {"Name": f"{NS}:void_crystal_ore"}}]))
D("worldgen/placed_feature/void_crystal_ore_overworld.json", {"feature": f"{NS}:void_crystal_ore_overworld", "placement": [
    {"type": "minecraft:count", "count": 3}, {"type": "minecraft:in_square"},
    {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform",
                                                  "min_inclusive": {"absolute": -64}, "max_inclusive": {"absolute": 16}}},
    {"type": "minecraft:biome"}]})

D("worldgen/configured_feature/void_tree.json", {"type": "minecraft:tree", "config": {
    "trunk_provider": {"type": "minecraft:simple_state_provider", "state": {"Name": f"{NS}:void_log", "Properties": {"axis": "y"}}},
    "trunk_placer": {"type": "minecraft:straight_trunk_placer", "base_height": 5, "height_rand_a": 2, "height_rand_b": 1},
    "foliage_provider": {"type": "minecraft:simple_state_provider", "state": {"Name": f"{NS}:void_leaves", "Properties": {
        "distance": "7", "persistent": "false", "waterlogged": "false"}}},
    "foliage_placer": {"type": "minecraft:blob_foliage_placer", "radius": 2, "offset": 0, "height": 3},
    "minimum_size": {"type": "minecraft:two_layers_feature_size", "limit": 1, "lower_size": 0, "upper_size": 1},
    "dirt_provider": {"type": "minecraft:simple_state_provider", "state": {"Name": f"{NS}:void_soil"}},
    "decorators": [], "ignore_vines": True, "force_dirt": False}})
D("worldgen/placed_feature/void_tree.json", {"feature": f"{NS}:void_tree", "placement": [
    {"type": "minecraft:count", "count": 6}, {"type": "minecraft:in_square"},
    {"type": "minecraft:heightmap", "heightmap": "OCEAN_FLOOR"},
    {"type": "minecraft:block_predicate_filter", "predicate": {
        "type": "minecraft:would_survive", "state": {"Name": f"{NS}:void_sapling"}}},
    {"type": "minecraft:biome"}]})
print("data generated")
