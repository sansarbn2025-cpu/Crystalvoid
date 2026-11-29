package dev.crystalvoid;

import dev.crystalvoid.block.ModBlocks;
import dev.crystalvoid.entity.ModEntities;
import dev.crystalvoid.item.ModItems;
import dev.crystalvoid.portal.PortalTeleporter;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.biome.v1.BiomeModifications;
import net.fabricmc.fabric.api.biome.v1.BiomeSelectors;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.util.Identifier;
import net.minecraft.world.World;
import net.minecraft.world.gen.GenerationStep;
import net.minecraft.world.gen.feature.PlacedFeature;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class Crystalvoid implements ModInitializer {
	public static final String MOD_ID = "crystalvoid";
	public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

	/** The custom dimension: crystalvoid:crystalvoid */
	public static final RegistryKey<World> CRYSTALVOID_WORLD = RegistryKey.of(RegistryKeys.WORLD, id("crystalvoid"));

	public static Identifier id(String path) {
		return Identifier.of(MOD_ID, path);
	}

	@Override
	public void onInitialize() {
		ModBlocks.init();
		ModEntities.init();
		ModItems.init();
		PortalTeleporter.init();

		// Void Crystal Ore also appears (rarely, deep underground) in the Overworld so that
		// the first Void Crystal can be obtained without already being in Crystalvoid.
		BiomeModifications.addFeature(
				BiomeSelectors.foundInOverworld(),
				GenerationStep.Feature.UNDERGROUND_ORES,
				RegistryKey.of(RegistryKeys.PLACED_FEATURE, id("void_crystal_ore_overworld")));

		LOGGER.info("Crystalvoid loaded.");
	}
}
