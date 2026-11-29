package dev.crystalvoid.block;

import dev.crystalvoid.Crystalvoid;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.Fertilizable;
import net.minecraft.block.ShapeContext;
import net.minecraft.registry.Registry;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.registry.entry.RegistryEntry;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.random.Random;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.world.BlockView;
import net.minecraft.world.World;
import net.minecraft.world.WorldView;
import net.minecraft.world.gen.feature.ConfiguredFeature;
import net.minecraft.world.tick.ScheduledTickView;

import java.util.Optional;

/** Void Sapling: plantable on Void Soil / Void Grass / any dirt, grows into the Void Tree. */
public class VoidSaplingBlock extends Block implements Fertilizable {
	private static final VoxelShape SHAPE = Block.createCuboidShape(2.0, 0.0, 2.0, 14.0, 12.0, 14.0);
	private static final RegistryKey<ConfiguredFeature<?, ?>> TREE =
			RegistryKey.of(RegistryKeys.CONFIGURED_FEATURE, Crystalvoid.id("void_tree"));

	public VoidSaplingBlock(Settings settings) {
		super(settings);
	}

	@Override
	protected VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		return SHAPE;
	}

	@Override
	protected boolean canPlaceAt(BlockState state, WorldView world, BlockPos pos) {
		BlockState below = world.getBlockState(pos.down());
		return below.isOf(ModBlocks.VOID_SOIL) || below.isOf(ModBlocks.VOID_GRASS) || below.isIn(BlockTags.DIRT);
	}

	@Override
	protected BlockState getStateForNeighborUpdate(BlockState state, WorldView world, ScheduledTickView tickView,
												   BlockPos pos, Direction direction, BlockPos neighborPos,
												   BlockState neighborState, Random random) {
		if (direction == Direction.DOWN && !state.canPlaceAt(world, pos)) {
			return Blocks.AIR.getDefaultState();
		}
		return state;
	}

	@Override
	protected void randomTick(BlockState state, ServerWorld world, BlockPos pos, Random random) {
		if (random.nextInt(7) == 0) {
			tryGrow(world, pos, random);
		}
	}

	private void tryGrow(ServerWorld world, BlockPos pos, Random random) {
		Registry<ConfiguredFeature<?, ?>> registry = world.getRegistryManager().getOrThrow(RegistryKeys.CONFIGURED_FEATURE);
		Optional<RegistryEntry.Reference<ConfiguredFeature<?, ?>>> entry = registry.getOptional(TREE);
		if (entry.isEmpty()) {
			return;
		}
		ConfiguredFeature<?, ?> feature = entry.get().value();
		BlockState old = world.getBlockState(pos);
		world.setBlockState(pos, Blocks.AIR.getDefaultState(), Block.NO_REDRAW);
		if (!feature.generate(world, world.getChunkManager().getChunkGenerator(), random, pos)) {
			world.setBlockState(pos, old, Block.NO_REDRAW);
		}
	}

	@Override
	public boolean isFertilizable(WorldView world, BlockPos pos, BlockState state) {
		return true;
	}

	@Override
	public boolean canGrow(World world, Random random, BlockPos pos, BlockState state) {
		return random.nextFloat() < 0.45f;
	}

	@Override
	public void grow(ServerWorld world, Random random, BlockPos pos, BlockState state) {
		tryGrow(world, pos, random);
	}
}
