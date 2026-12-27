class_name Controle extends Control
## Controle na tela do celular: alavanca na esquerda e botoes redondos na direita, em pixel art
const ICO := {
	"MIRAR": ["......x......", "......x......", "....xxxxx....", "...x..x..x...", "..x.......x..", "..x.......x..", "xxxx..x..xxxx", "..x.......x..", "..x.......x..", "...x..x..x...", "....xxxxx....", "......x......", "......x......"],
	"CORRER": ["........xx...", "........xx...", "....xxxx.....", "...x.xxxx..x.", "..x..xx.xxx..", "....xxx......", "....xxxx.....", "...xx..xx....", "..xx....x....", "xxx.....xx...", "x............", ".............", "............."],
	"BATER": [".............", "..xx.xx.xx...", ".xxx.xx.xx.x.", ".xxx.xx.xx.xx", ".xxx.xx.xx.xx", ".xxxxxxxxx.xx", ".x.......xxxx", ".xxxxxxxxxxxx", ".xxxxxxxxxxx.", "..xxxxxxxxx..", "...xxxxxxx...", "...xxxxxxx...", "............."],
	"ATIRAR": [".............", ".............", "xxxxxxxxxxxx.", "xxxxxxxxxxxxx", "xxxxxxxxxxxxx", ".xxxxxxxx....", ".xxxx.x.x....", ".xxx..x.x....", "xxxx.xxx.....", "xxxx.........", "xxxx.........", "xxxx.........", "............."],
	"RECARREGAR": ["....xxxxx..x.", "..xxx...xxxx.", ".xx......xxx.", ".x......xxxx.", "xx....x......", "x....xxx.....", "x....xxx....x", ".....xxx....x", "...........xx", ".xxxx......x.", ".xxx......xx.", ".xxxx...xxx..", ".x..xxxxx...."],
	"MAO": [".....xx......", ".....xx......", ".....xx......", ".....xxxx....", ".xx..xxxxxx..", ".xxx.xxxxxxx.", "..xxxxxxxxxx.", "...xxxxxxxxx.", "...xxxxxxxxx.", "....xxxxxxx..", ".....xxxxxx..", ".....xxxxxx..", "............."]}
static var figs := {}
const RB := 29; const RP := 13; const ALC := 34.0      # raio da base e da bola, em pontos; ate onde a bola vai
var px := 2.0; var casa := Vector2.ZERO; var forca := 0.0; var bola := Vector2.ZERO

## disco com beirada, brilho em cima e sombra embaixo. Apertado, ele desce
static func disco(n: int, ico: String, fundo: String, aro: String, tinta: String, baixo := false) -> Texture2D:
	var k := "%d%s%s%s%s%s" % [n, ico, fundo, aro, tinta, baixo]
	if figs.has(k): return figs[k]
	var im := Image.create(n, n + 3, false, Image.FORMAT_RGBA8); var r := n / 2.0; var dy := 3 if baixo else 0; var f := D.cor(fundo); var a := D.cor(aro)
	for y in n + 3:
		for x in n:
			var d := Vector2(x + .5 - r, y + .5 - r - dy).length()
			if d <= r: im.set_pixel(x, y, a if d > r - 1.2 else a.darkened(.55) if d > r - 2.4 else f.lightened(.16) if d > r - 4 and y - dy < r * .62 else f)
			elif Vector2(x + .5 - r, y + .5 - r - 3).length() <= r: im.set_pixel(x, y, D.cor("#050609e0"))
	if ICO.has(ico):
		var L: Array = ICO[ico]; var o := (n - 13) / 2
		for y in 13:
			for x in 13:
				if L[y][x] == "x": im.set_pixel(x + o, y + o + dy, D.cor(tinta))
	figs[k] = ImageTexture.create_from_image(im); return figs[k]

func _init() -> void: texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; mouse_filter = MOUSE_FILTER_IGNORE; set_anchors_preset(Control.PRESET_FULL_RECT)
func raio() -> float: return RB * px
## o dedo que cai na alavanca parte do meio dela; em outro lugar, a alavanca vai ate o dedo
func origem(p: Vector2) -> Vector2: return casa if p.distance_to(casa) <= raio() else p
## dedo longe demais puxa a alavanca junto, para virar de lado rapido
func puxa(o: Vector2, p: Vector2) -> Vector2: return o if p.distance_to(o) <= raio() else p - (p - o).limit_length(raio())
func _process(dt: float) -> void:
	if not is_visible_in_tree(): return
	var on: bool = Luta.dedo != null; forca = move_toward(forca, 1.0 if on else 0.0, dt * 7); bola = Luta.dedo.v.limit_length(ALC) if on else bola.move_toward(Vector2.ZERO, dt * 420); queue_redraw()
func _draw() -> void:
	var c: Vector2 = Luta.dedo.o if Luta.dedo != null else casa; var m := raio(); c = Vector2(clampf(c.x, m, size.x - m), clampf(c.y, m, size.y - m)); var cor := Color(1, 1, 1, lerpf(.62, .95, forca))
	poe(disco(RB * 2, "", "#0c0e1299", "#6d6a5c", ""), c, cor)
	for i in 4:   # setas nos quatro lados; acende a do lado que ele vai
		var d := Vector2.RIGHT.rotated(i * PI / 2); var aceso := bola.length() > 12 and bola.normalized().dot(d) > .5; var t := D.cor("#ffcf4a" if aceso else "#8f8b78"); t.a = cor.a
		for j in 4: var q := c + d * (RB - 5 - j) * px; var w := (j * 2 + 1) * px; var l := Vector2(px, w) if i % 2 == 0 else Vector2(w, px); draw_rect(Rect2(q - l / 2, l), t)
	poe(disco(RP * 2, "", "#4a4d52", "#d8c79a", "", false), c + bola, cor)
func poe(t: Texture2D, c: Vector2, cor: Color) -> void: var s := t.get_size() * px; draw_texture_rect(t, Rect2(((c - Vector2(s.x, s.x) / 2) / px).round() * px, s), false, cor)
