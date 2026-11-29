package dev.crystalvoid.item;

import dev.crystalvoid.Crystalvoid;
import dev.crystalvoid.block.ModBlocks;
import dev.crystalvoid.entity.ModEntities;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.minecraft.item.Item;
import net.minecraft.item.ItemGroup;
import net.minecraft.item.ItemStack;
import net.minecraft.item.SpawnEggItem;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.text.Text;

import java.util.function.Function;

public final class ModItems {
	private ModItems() {}

	public static final Item VOID_CRYSTAL = register("void_crystal", VoidCrystalItem::new);

	public static final Item PURPLE_SILVERFISH_SPAWN_EGG = register("purple_silverfish_spawn_egg",
			settings -> new SpawnEggItem(ModEntities.PURPLE_SILVERFISH, settings));

	private static Item register(String name, Function<Item.Settings, Item> factory) {
		RegistryKey<Item> key = RegistryKey.of(RegistryKeys.ITEM, Crystalvoid.id(name));
		Item item = factory.apply(new Item.Settings().registryKey(key));
		return Registry.register(Registries.ITEM, key, item);
	}

	public static void init() {
		Registry.register(Registries.ITEM_GROUP, RegistryKey.of(RegistryKeys.ITEM_GROUP, Crystalvoid.id("main")),
				FabricItemGroup.builder()
						.icon(() -> new ItemStack(VOID_CRYSTAL))
						.displayName(Text.translatable("itemGroup.crystalvoid"))
						.entries((context, entries) -> {
							entries.add(VOID_CRYSTAL);
							entries.add(ModBlocks.VOID_CRYSTAL_ORE);
							entries.add(ModBlocks.VOID_CRYSTAL_FRAME);
							entries.add(ModBlocks.VOID_STONE);
							entries.add(ModBlocks.VOID_SOIL);
							entries.add(ModBlocks.VOID_GRASS);
							entries.add(ModBlocks.VOID_LOG);
							entries.add(ModBlocks.VOID_PLANKS);
							entries.add(ModBlocks.VOID_LEAVES);
							entries.add(ModBlocks.VOID_SAPLING);
							entries.add(PURPLE_SILVERFISH_SPAWN_EGG);
						})
						.build());
	}
}
