package dev.crystalvoid.entity;

import dev.crystalvoid.block.ModBlocks;
import net.minecraft.block.BlockState;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.SpawnReason;
import net.minecraft.entity.attribute.DefaultAttributeContainer;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.mob.MobEntity;
import net.minecraft.entity.mob.SilverfishEntity;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.Difficulty;
import net.minecraft.world.ServerWorldAccess;
import net.minecraft.world.World;

/**
 * Purple Silverfish: a separately registered mob (crystalvoid:purple_silverfish).
 * It re-uses the vanilla silverfish behaviour but is NOT the vanilla entity, has its own
 * attributes, spawn rules, loot table, renderer and texture. Vanilla silverfish are untouched.
 */
public class PurpleSilverfishEntity extends SilverfishEntity {
	public PurpleSilverfishEntity(EntityType<? extends SilverfishEntity> entityType, World world) {
		super(entityType, world);
	}

	public static DefaultAttributeContainer.Builder createPurpleSilverfishAttributes() {
		return MobEntity.createMobAttributes()
				.add(EntityAttributes.MAX_HEALTH, 14.0)
				.add(EntityAttributes.MOVEMENT_SPEED, 0.30)
				.add(EntityAttributes.ATTACK_DAMAGE, 3.0);
	}

	public static boolean canSpawnHere(EntityType<PurpleSilverfishEntity> type, ServerWorldAccess world,
									   SpawnReason reason, BlockPos pos, Random random) {
		if (world.getDifficulty() == Difficulty.PEACEFUL) {
			return false;
		}
		BlockState below = world.getBlockState(pos.down());
		boolean voidGround = below.isOf(ModBlocks.VOID_STONE) || below.isOf(ModBlocks.VOID_SOIL)
				|| below.isOf(ModBlocks.VOID_GRASS);
		return voidGround && MobEntity.canMobSpawn(type, world, reason, pos, random);
	}
}
