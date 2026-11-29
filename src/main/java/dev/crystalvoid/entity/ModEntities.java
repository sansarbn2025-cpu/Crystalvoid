package dev.crystalvoid.entity;

import dev.crystalvoid.Crystalvoid;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.SpawnGroup;
import net.minecraft.entity.SpawnLocationTypes;
import net.minecraft.entity.SpawnRestriction;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.world.Heightmap;

public final class ModEntities {
	private ModEntities() {}

	private static final RegistryKey<EntityType<?>> PURPLE_SILVERFISH_KEY =
			RegistryKey.of(RegistryKeys.ENTITY_TYPE, Crystalvoid.id("purple_silverfish"));

	public static final EntityType<PurpleSilverfishEntity> PURPLE_SILVERFISH = Registry.register(
			Registries.ENTITY_TYPE, PURPLE_SILVERFISH_KEY,
			EntityType.Builder.create(PurpleSilverfishEntity::new, SpawnGroup.MONSTER)
					.dimensions(0.4f, 0.3f)
					.maxTrackingRange(8)
					.build(PURPLE_SILVERFISH_KEY));

	public static void init() {
		FabricDefaultAttributeRegistry.register(PURPLE_SILVERFISH, PurpleSilverfishEntity.createPurpleSilverfishAttributes());
		SpawnRestriction.register(PURPLE_SILVERFISH, SpawnLocationTypes.ON_GROUND,
				Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, PurpleSilverfishEntity::canSpawnHere);
	}
}
