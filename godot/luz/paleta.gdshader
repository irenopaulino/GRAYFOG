shader_type canvas_item;
// trava de cor: tudo que aparece no mundo cai na cor mais proxima da paleta do jogo
uniform sampler2D lut : filter_nearest;
uniform float liga = 1.0;
void fragment() {
	vec4 c = texture(TEXTURE, UV); ivec3 q = ivec3(clamp(floor(c.rgb * 31.0 + .5), 0.0, 31.0));
	COLOR = vec4(mix(c.rgb, texelFetch(lut, ivec2(q.b * 32 + q.r, q.g), 0).rgb, liga), 1.0);
}
