# Crystalvoid (Fabric, Minecraft 1.21.4, Java 21)

Genuinely new content (no recoloured vanilla blocks):

* Blocks: Void Stone, Void Soil, Void Grass, Void Crystal Ore, Void Log, Void Planks, Void Leaves, Void Sapling, Void Crystal Frame, Crystalvoid Portal
* Items: Void Crystal, Purple Silverfish Spawn Egg
* Mob: `crystalvoid:purple_silverfish` (own entity class, renderer, texture, attributes, loot, spawn rules)
* Dimension: `crystalvoid:crystalvoid` (custom noise terrain, custom biome, no End generator)
* Physical portal: build a frame of Void Crystal Frame blocks (min. 2x3 interior, up to 21x21), right-click the frame with a Void Crystal.

## Survival progression
1. Find Void Crystal Ore in the Overworld (rare, deep underground, Y -64..16) - needs an iron pickaxe or better. Silk Touch gives the ore, Fortune increases drops.
2. Craft Void Crystal Frames: 2 Void Crystal + 2 Void Stone (diagonal pattern) -> 4 frames. Build a frame (e.g. 4 wide x 5 high), right-click it with a Void Crystal.
3. Walk into the portal. A return portal is generated automatically in Crystalvoid; walking into it brings you back to the Overworld.
4. In Crystalvoid, Purple Silverfish drop Void Crystals and Void Crystal Ore is common.

Creative mode: everything is in the "Crystalvoid" creative tab.

## Build
GitHub Actions builds the mod automatically (`.github/workflows/build.yml`). Locally: install Gradle 8.12 + JDK 21 and run `gradle build`; the jar is `build/libs/Crystalvoid-1.21.4.jar`.

`tools/` contains the scripts that generated the textures and JSON files, and a static validator.
