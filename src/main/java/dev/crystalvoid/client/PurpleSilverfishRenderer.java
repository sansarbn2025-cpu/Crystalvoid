package dev.crystalvoid.client;

import dev.crystalvoid.Crystalvoid;
import dev.crystalvoid.entity.PurpleSilverfishEntity;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.MobEntityRenderer;
import net.minecraft.client.render.entity.model.EntityModelLayers;
import net.minecraft.client.render.entity.model.SilverfishEntityModel;
import net.minecraft.client.render.entity.state.LivingEntityRenderState;
import net.minecraft.util.Identifier;

/** Own renderer for the Purple Silverfish, using the silverfish model shape with an original purple texture. */
public class PurpleSilverfishRenderer extends MobEntityRenderer<PurpleSilverfishEntity, LivingEntityRenderState, SilverfishEntityModel> {
	private static final Identifier TEXTURE = Crystalvoid.id("textures/entity/purple_silverfish.png");

	public PurpleSilverfishRenderer(EntityRendererFactory.Context context) {
		super(context, new SilverfishEntityModel(context.getPart(EntityModelLayers.SILVERFISH)), 0.3f);
	}

	@Override
	public Identifier getTexture(LivingEntityRenderState state) {
		return TEXTURE;
	}

	@Override
	public LivingEntityRenderState createRenderState() {
		return new LivingEntityRenderState();
	}
}
