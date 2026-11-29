package dev.crystalvoid.portal;

import dev.crystalvoid.block.ModBlocks;
import dev.crystalvoid.block.VoidPortalBlock;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.Heightmap;

/**
 * Finds an existing portal near the target coordinates or builds a new one on a safe platform.
 * The returned position is always a standing position next to the portal (never inside blocks,
 * never over the void) and the platform is repaired if needed.
 */
public final class PortalPlacer {
	private PortalPlacer() {}

	public record Placement(Vec3d pos, float yaw) {}

	private static final int SEARCH_RADIUS = 12;

	public static Placement findOrCreate(ServerWorld world, BlockPos origin) {
		int x = origin.getX();
		int z = origin.getZ();
		world.getChunk(x >> 4, z >> 4); // make sure the chunk is generated and loaded
		int top = world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, x, z);

		int worldMin = world.getBottomY();
		int worldMax = worldMin + world.getHeight() - 1;
		int minY = Math.max(worldMin, top - 24);
		int maxY = Math.min(worldMax, top + 16);

		BlockPos best = null;
		double bestDist = Double.MAX_VALUE;
		BlockPos.Mutable cursor = new BlockPos.Mutable();
		for (int dx = -SEARCH_RADIUS; dx <= SEARCH_RADIUS; dx++) {
			for (int dz = -SEARCH_RADIUS; dz <= SEARCH_RADIUS; dz++) {
				for (int y = minY; y <= maxY; y++) {
					cursor.set(x + dx, y, z + dz);
					if (world.getBlockState(cursor).isOf(ModBlocks.VOID_PORTAL)) {
						double dist = dx * dx + dz * dz + (y - top) * (double) (y - top) * 0.25;
						if (dist < bestDist) {
							bestDist = dist;
							best = cursor.toImmutable();
						}
					}
				}
			}
		}
		if (best != null) {
			return placementNextTo(world, best);
		}

		int base = Math.max(worldMin + 6, Math.min(top, worldMax - 8));
		return build(world, new BlockPos(x, base, z));
	}

	private static Placement placementNextTo(ServerWorld world, BlockPos portalCell) {
		BlockPos low = portalCell;
		while (world.getBlockState(low.down()).isOf(ModBlocks.VOID_PORTAL)) {
			low = low.down();
		}
		Direction.Axis axis = world.getBlockState(low).get(VoidPortalBlock.AXIS);
		Direction front = axis == Direction.Axis.X ? Direction.SOUTH : Direction.EAST;
		BlockPos a = low.offset(front);
		BlockPos b = low.offset(front.getOpposite());

		BlockPos stand;
		Direction toward; // direction the player should look at (towards the portal)
		if (standable(world, a) || !standable(world, b)) {
			stand = a;
			toward = front.getOpposite();
		} else {
			stand = b;
			toward = front;
		}
		// Make sure the spot is really safe.
		if (!world.getBlockState(stand.down()).isSolidBlock(world, stand.down())) {
			world.setBlockState(stand.down(), ModBlocks.VOID_STONE.getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		if (!world.getBlockState(stand).isAir()) {
			world.setBlockState(stand, Blocks.AIR.getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		if (!world.getBlockState(stand.up()).isAir()) {
			world.setBlockState(stand.up(), Blocks.AIR.getDefaultState(), Block.NOTIFY_LISTENERS);
		}
		return new Placement(Vec3d.ofBottomCenter(stand), yawOf(toward));
	}

	private static boolean standable(ServerWorld world, BlockPos pos) {
		return world.getBlockState(pos.down()).isSolidBlock(world, pos.down())
				&& world.getBlockState(pos).isAir()
				&& world.getBlockState(pos.up()).isAir();
	}

	/** Builds a 4x5 frame (2x3 portal) on a small Void Stone platform. Frame bottom is at base-1. */
	private static Placement build(ServerWorld world, BlockPos base) {
		int cx = base.getX();
		int cz = base.getZ();
		int by = base.getY();
		BlockState air = Blocks.AIR.getDefaultState();
		BlockState stone = ModBlocks.VOID_STONE.getDefaultState();
		BlockState frame = ModBlocks.VOID_CRYSTAL_FRAME.getDefaultState();
		BlockState portal = ModBlocks.VOID_PORTAL.getDefaultState().with(VoidPortalBlock.AXIS, Direction.Axis.X);

		for (int x = cx - 2; x <= cx + 3; x++) {
			for (int z = cz - 2; z <= cz + 2; z++) {
				world.setBlockState(new BlockPos(x, by - 1, z), stone, Block.NOTIFY_LISTENERS);
				for (int y = by; y <= by + 4; y++) {
					world.setBlockState(new BlockPos(x, y, z), air, Block.NOTIFY_LISTENERS);
				}
			}
		}
		for (int x = cx - 1; x <= cx + 2; x++) {
			world.setBlockState(new BlockPos(x, by - 1, cz), frame, Block.NOTIFY_LISTENERS);
			world.setBlockState(new BlockPos(x, by + 3, cz), frame, Block.NOTIFY_LISTENERS);
		}
		for (int y = by; y <= by + 2; y++) {
			world.setBlockState(new BlockPos(cx - 1, y, cz), frame, Block.NOTIFY_LISTENERS);
			world.setBlockState(new BlockPos(cx + 2, y, cz), frame, Block.NOTIFY_LISTENERS);
			world.setBlockState(new BlockPos(cx, y, cz), portal, Block.NOTIFY_LISTENERS);
			world.setBlockState(new BlockPos(cx + 1, y, cz), portal, Block.NOTIFY_LISTENERS);
		}
		return new Placement(new Vec3d(cx + 1.0, by, cz + 1.5), 180.0f);
	}

	private static float yawOf(Direction direction) {
		return switch (direction) {
			case WEST -> 90.0f;
			case NORTH -> 180.0f;
			case EAST -> 270.0f;
			default -> 0.0f;
		};
	}
}
