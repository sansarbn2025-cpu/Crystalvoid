package dev.crystalvoid.portal;

import dev.crystalvoid.block.ModBlocks;
import dev.crystalvoid.block.VoidPortalBlock;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.World;

/** Detects and validates a rectangular Void Crystal Frame and fills it with portal blocks. */
public final class PortalShape {
	private static final int MAX_SIZE = 21;
	private static final int MIN_WIDTH = 2;
	private static final int MIN_HEIGHT = 3;

	private final BlockPos bottomLeft;
	private final Direction right;
	private final Direction.Axis axis;
	private final int width;
	private final int height;

	private PortalShape(BlockPos bottomLeft, Direction right, Direction.Axis axis, int width, int height) {
		this.bottomLeft = bottomLeft;
		this.right = right;
		this.axis = axis;
		this.width = width;
		this.height = height;
	}

	/** Tries to find a valid frame that contains {@code start} as an interior cell; lights it if {@code place}. */
	public static boolean tryLight(World world, BlockPos start, boolean place) {
		for (Direction.Axis axis : new Direction.Axis[] {Direction.Axis.X, Direction.Axis.Z}) {
			PortalShape shape = find(world, start, axis);
			if (shape != null) {
				if (place) {
					shape.fill(world);
				}
				return true;
			}
		}
		return false;
	}

	private static boolean isEmpty(World world, BlockPos pos) {
		BlockState state = world.getBlockState(pos);
		return state.isAir() || state.isOf(ModBlocks.VOID_PORTAL);
	}

	private static boolean isFrame(World world, BlockPos pos) {
		return world.getBlockState(pos).isOf(ModBlocks.VOID_CRYSTAL_FRAME);
	}

	private static PortalShape find(World world, BlockPos start, Direction.Axis axis) {
		if (!isEmpty(world, start)) {
			return null;
		}
		Direction right = axis == Direction.Axis.X ? Direction.EAST : Direction.SOUTH;
		Direction left = right.getOpposite();

		BlockPos pos = start;
		int guard = 0;
		while (guard++ < MAX_SIZE + 1 && isEmpty(world, pos.down())) {
			pos = pos.down();
		}
		if (!isFrame(world, pos.down())) {
			return null;
		}
		guard = 0;
		while (guard++ < MAX_SIZE + 1 && isEmpty(world, pos.offset(left))) {
			pos = pos.offset(left);
		}
		if (!isFrame(world, pos.offset(left))) {
			return null;
		}

		int width = 0;
		while (width <= MAX_SIZE && isEmpty(world, pos.offset(right, width))) {
			width++;
		}
		if (width < MIN_WIDTH || width > MAX_SIZE || !isFrame(world, pos.offset(right, width))) {
			return null;
		}

		int height = 0;
		boolean rowFree = true;
		while (rowFree && height <= MAX_SIZE) {
			for (int i = 0; i < width; i++) {
				if (!isEmpty(world, pos.up(height).offset(right, i))) {
					rowFree = false;
					break;
				}
			}
			if (rowFree) {
				height++;
			}
		}
		if (height < MIN_HEIGHT || height > MAX_SIZE) {
			return null;
		}

		for (int i = 0; i < width; i++) {
			if (!isFrame(world, pos.down().offset(right, i)) || !isFrame(world, pos.up(height).offset(right, i))) {
				return null;
			}
		}
		for (int j = 0; j < height; j++) {
			if (!isFrame(world, pos.up(j).offset(left)) || !isFrame(world, pos.up(j).offset(right, width))) {
				return null;
			}
		}

		boolean hasAir = false;
		for (int i = 0; i < width && !hasAir; i++) {
			for (int j = 0; j < height; j++) {
				if (world.getBlockState(pos.offset(right, i).up(j)).isAir()) {
					hasAir = true;
					break;
				}
			}
		}
		return hasAir ? new PortalShape(pos, right, axis, width, height) : null;
	}

	private void fill(World world) {
		BlockState portal = ModBlocks.VOID_PORTAL.getDefaultState().with(VoidPortalBlock.AXIS, axis);
		for (int i = 0; i < width; i++) {
			for (int j = 0; j < height; j++) {
				world.setBlockState(bottomLeft.offset(right, i).up(j), portal, Block.NOTIFY_LISTENERS);
			}
		}
	}
}
