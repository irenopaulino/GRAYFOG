shader_type canvas_item;
#include "comum.gdshaderinc"
uniform sampler2D tb : filter_nearest;
uniform sampler2D tf : filter_nearest;
// so onde a mascara diz que e agua: cada linha anda de lado em pontos inteiros, mais forte perto da margem
uniform float passo = 0.0;
uniform float linha = 237.0;
uniform sampler2D mascara : filter_nearest;
void fragment() {
	vec2 n = 1.0 / TEXTURE_PIXEL_SIZE; float y = floor(UV.y * n.y); float d = y - linha; vec2 u = UV;
	if (d > 2.0 && texture(mascara, UV).r > .5) {
		u.x += floor(sin(y * 1.9 + passo * 1.3) * min(2.2, .7 + d * .025) + sin(y * .37 - passo * .5) * .6 + .5) / n.x;
		if (u.x < 0.0 || u.x > 1.0 || texture(mascara, u).r < .5) u = UV;
	}
	COLOR = vec4(tinta(TEXTURE, tb, tf, u, floor(UV * n)), 1.0);
}
