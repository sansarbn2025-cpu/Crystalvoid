package dev.crystalvoid.block;

import dev.crystalvoid.Crystalvoid;
import net.minecraft.block.AbstractBlock;
import net.minecraft.block.Block;
import net.minecraft.block.LeavesBlock;
import net.minecraft.block.MapColor;
import net.minecraft.block.PillarBlock;
import net.minecraft.item.BlockItem;
import net.minecraft.item.Item;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.sound.BlockSoundGroup;
import net.minecraft.util.Identifier;

import java.util.function.Function;

public final class ModBlocks {
	private ModBlocks() {}

	public static final Block VOID_STONE = register("void_stone", Block::new,
			AbstractBlock.Settings.create().mapColor(MapColor.PURPLE).strength(1.5f, 6.0f).requiresTool().sounds(BlockSoundGroup.STONE), true);

	public static final Block VOID_SOIL = register("void_soil", Block::new,
			AbstractBlock.Settings.create().mapColor(MapColor.PURPLE).strength(0.5f).sounds(BlockSoundGroup.GRAVEL), true);

	public static final Block VOID_GRASS = register("void_grass", Block::new,
			AbstractBlock.Settings.create().mapColor(MapColor.LIGHT_BLUE).strength(0.6f).sounds(BlockSoundGroup.GRASS), true);

	public static final Block VOID_CRYSTAL_ORE = register("void_crystal_ore", Block::new,
			AbstractBlock.Settings.create().mapColor(MapColor.PURPLE).strength(3.0f, 3.0f).requiresTool().sounds(BlockSoundGroup.STONE), true);

	public static final Block VOID_LOG = register("void_log", PillarBlock::new,
			AbstractBlock.Settings.create().mapColor(MapColor.BLUE).strength(2.0f).sounds(BlockSoundGroup.WOOD), true);

	public static final Block VOID_PLANKS = register("void_planks", Block::new,
			AbstractBlock.Settings.create().mapColor(MapColor.LIGHT_BLUE).strength(2.0f, 3.0f).sounds(BlockSoundGroup.WOOD), true);

	public static final Block VOID_LEAVES = register("void_leaves", LeavesBlock::new,
			AbstractBlock.Settings.create().mapColor(MapColor.PURPLE).strength(0.2f).ticksRandomly()
					.sounds(BlockSoundGroup.GRASS).nonOpaque()
					.allowsSpawning((state, world, pos, type) -> false)
					.suffocates((state, world, pos) -> false)
					.blockVision((state, world, pos) -> false), true);

	public static final Block VOID_SAPLING = register("void_sapling", VoidSaplingBlock::new,
			AbstractBlock.Settings.create().mapColor(MapColor.PURPLE).noCollision().ticksRandomly().breakInstantly()
					.nonOpaque().sounds(BlockSoundGroup.GRASS), true);

	public static final Block VOID_CRYSTAL_FRAME = register("void_crystal_frame", Block::new,
			AbstractBlock.Settings.create().mapColor(MapColor.PURPLE).strength(5.0f, 20.0f).requiresTool()
					.luminance(state -> 6).sounds(BlockSoundGroup.AMETHYST_BLOCK), true);

	public static final Block VOID_PORTAL = register("void_portal", VoidPortalBlock::new,
			AbstractBlock.Settings.create().mapColor(MapColor.PURPLE).noCollision().strength(-1.0f)
					.luminance(state -> 11).sounds(BlockSoundGroup.GLASS).dropsNothing(), false);

	private static <T extends Block> T register(String name, Function<AbstractBlock.Settings, T> factory,
												AbstractBlock.Settings settings, boolean withItem) {
		Identifier id = Crystalvoid.id(name);
		RegistryKey<Block> key = RegistryKey.of(RegistryKeys.BLOCK, id);
		T block = factory.apply(settings.registryKey(key));
		Registry.register(Registries.BLOCK, key, block);
		if (withItem) {
			RegistryKey<Item> itemKey = RegistryKey.of(RegistryKeys.ITEM, id);
			Registry.register(Registries.ITEM, itemKey, new BlockItem(block, new Item.Settings().registryKey(itemKey)));
		}
		return block;
	}

	public static void init() {
		// Loading this class registers everything above.
	}
}
