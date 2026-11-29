package dev.crystalvoid.portal;

import dev.crystalvoid.Crystalvoid;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.entity.Entity;
import net.minecraft.registry.RegistryKey;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.TeleportTarget;
import net.minecraft.world.World;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * Server-side teleportation between the Overworld and Crystalvoid.
 * Teleports are queued and executed at the end of the server tick (never in the middle of
 * entity collision processing) and protected by a per-player cooldown to prevent loops.
 */
public final class PortalTeleporter {
	private PortalTeleporter() {}

	private static final int COOLDOWN_TICKS = 60;
	private static final Map<UUID, Integer> LAST_CONTACT = new HashMap<>();
	private static final List<Runnable> QUEUE = new ArrayList<>();

	public static void init() {
		ServerTickEvents.END_SERVER_TICK.register(server -> {
			if (!QUEUE.isEmpty()) {
				List<Runnable> tasks = new ArrayList<>(QUEUE);
				QUEUE.clear();
				for (Runnable task : tasks) {
					try {
						task.run();
					} catch (Exception e) {
						Crystalvoid.LOGGER.error("Portal teleport failed", e);
					}
				}
			}
		});
	}

	public static void request(World world, BlockPos portalPos, Entity entity) {
		if (world.isClient() || !(entity instanceof ServerPlayerEntity player)) {
			return;
		}
		MinecraftServer server = player.getServer();
		if (server == null || !(world instanceof ServerWorld from)) {
			return;
		}
		int now = server.getTicks();
		Integer last = LAST_CONTACT.get(player.getUuid());
		LAST_CONTACT.put(player.getUuid(), now);
		if (last != null && now - last >= 0 && now - last < COOLDOWN_TICKS) {
			return; // still on cooldown (standing inside the portal refreshes it)
		}

		RegistryKey<World> targetKey = from.getRegistryKey() == Crystalvoid.CRYSTALVOID_WORLD
				? World.OVERWORLD : Crystalvoid.CRYSTALVOID_WORLD;
		ServerWorld target = server.getWorld(targetKey);
		if (target == null) {
			Crystalvoid.LOGGER.error("Target dimension {} is not loaded", targetKey.getValue());
			return;
		}
		BlockPos origin = player.getBlockPos();
		QUEUE.add(() -> teleport(player, target, origin, server));
	}

	private static void teleport(ServerPlayerEntity player, ServerWorld target, BlockPos origin, MinecraftServer server) {
		if (player.isRemoved()) {
			return;
		}
		PortalPlacer.Placement placement = PortalPlacer.findOrCreate(target, origin);
		Vec3d pos = placement.pos();
		player.teleportTo(new TeleportTarget(target, pos, Vec3d.ZERO, placement.yaw(), 0.0f, entity -> {}));
		LAST_CONTACT.put(player.getUuid(), server.getTicks());
	}
}
