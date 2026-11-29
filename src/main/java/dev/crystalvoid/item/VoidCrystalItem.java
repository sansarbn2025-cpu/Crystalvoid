package dev.crystalvoid.item;

import dev.crystalvoid.block.ModBlocks;
import dev.crystalvoid.portal.PortalShape;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemUsageContext;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.ActionResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.world.World;

/** Void Crystal: right-click a Void Crystal Frame with it to light the portal. */
public class VoidCrystalItem extends Item {
	public VoidCrystalItem(Settings settings) {
		super(settings);
	}

	@Override
	public ActionResult useOnBlock(ItemUsageContext context) {
		World world = context.getWorld();
		BlockPos pos = context.getBlockPos();
		if (!world.getBlockState(pos).isOf(ModBlocks.VOID_CRYSTAL_FRAME)) {
			return ActionResult.PASS;
		}
		boolean place = !world.isClient();
		for (Direction direction : Direction.values()) {
			if (PortalShape.tryLight(world, pos.offset(direction), place)) {
				if (place) {
					world.playSound(null, pos, SoundEvents.BLOCK_AMETHYST_BLOCK_CHIME, SoundCategory.BLOCKS, 1.0f, 0.8f);
					PlayerEntity player = context.getPlayer();
					if (player == null || !player.isCreative()) {
						context.getStack().decrement(1);
					}
				}
				return ActionResult.SUCCESS;
			}
		}
		return ActionResult.PASS;
	}
}
