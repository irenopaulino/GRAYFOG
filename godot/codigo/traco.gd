class_name Traco extends RefCounted
## Desenho ponto a ponto. Serve para a tela viva (g) e para figuras prontas guardadas em imagem (im)
var g: Node2D
var im: Image
var al := 1.0
static var discos := {}
static var MAO := ["..xx.......", ".x##x......", ".x##x......", ".x##xxx....", ".x##x##xx..", "xx##x##x#x.", "x#x#######x", "x#########x", ".x########x", "..x######x.", "..x######x."]
func tinta(c) -> Color:
	var k: Color = c if c is Color else D.cor(c)
	if al < 1: k.a *= al
	return k
func ret(c, x: float, y: float, w: float, h: float) -> void:
	if w <= 0 or h <= 0: return
	if im: im.fill_rect(Rect2i(roundi(x), roundi(y), roundi(w), roundi(h)), tinta(c))
	else: g.draw_rect(Rect2(floorf(x + .5), floorf(y + .5), w, h), tinta(c))
func reta(c, x: float, y: float, X: float, Y: float, e := 1) -> void:
	var n := ceili(maxf(absf(X - x), absf(Y - y))); var o := (e - 1) / 2.0; var k := tinta(c)
	var px := 0; var py := 0; var ax := 0; var ay := 0; var bx := 0; var by := 0
	for i in n + 1:
		var u := float(i) / n if n else 0.0; px = floori(x + (X - x) * u - o + .5); py = floori(y + (Y - y) * u - o + .5)
		if i == 0: ax = px; ay = py; bx = px; by = py; continue
		if (px == ax and px == bx) or (py == ay and py == by): bx = px; by = py; continue
		faixa_(k, ax, ay, bx, by, e); ax = px; ay = py; bx = px; by = py
	faixa_(k, ax, ay, bx, by, e)
func faixa_(k: Color, ax: int, ay: int, bx: int, by: int, e: int) -> void:
	var r := Rect2(mini(ax, bx), mini(ay, by), absi(bx - ax) + e, absi(by - ay) + e)
	if im: im.fill_rect(Rect2i(r), k)
	else: g.draw_rect(r, k)
func disco(c, x: float, y: float, r: int) -> void:
	if r < 1: return ret(c, x, y, 1, 1)
	if im:
		for j in range(-r, r + 1): var w := int(sqrt(maxf(0, r * r - j * j + .5 * r))); ret(c, x - w, y + j, 2 * w + 1, 1)
		return
	if not discos.has(r):
		var m := Image.create(2 * r + 3, 2 * r + 1, false, Image.FORMAT_LA8)
		for j in range(-r, r + 1): var w := int(sqrt(maxf(0, r * r - j * j + .5 * r))); m.fill_rect(Rect2i(r + 1 - w, j + r, 2 * w + 1, 1), Color.WHITE)
		discos[r] = ImageTexture.create_from_image(m)
	g.draw_texture(discos[r], Vector2(floorf(x + .5) - r - 1, floorf(y + .5) - r), tinta(c))
func elip(c, x: float, y: float, a: float, b: float) -> void:
	b = maxf(.6, b); var k := tinta(c); var X := roundi(x); var Y := roundi(y); var j := -floori(b)
	while j <= b:
		var w := roundi(a * sqrt(maxf(0, 1 - (j / b) ** 2)))
		if im: im.fill_rect(Rect2i(X - w, Y + j, 2 * w + 1, 1), k)
		else: g.draw_rect(Rect2(X - w, Y + j, 2 * w + 1, 1), k)
		j += 1
func mis(a: Array, b: Array, k: float) -> Color:
	k = clampf(k, 0, 1); return Color((a[0] + (b[0] - a[0]) * k) / 255.0, (a[1] + (b[1] - a[1]) * k) / 255.0, (a[2] + (b[2] - a[2]) * k) / 255.0)
func fig(cache: Dictionary, n: String, w: int, h: int, fn: Callable) -> Texture2D:
	if not cache.has(n):
		var t := Traco.new(); t.im = Image.create(w, h, false, Image.FORMAT_RGBA8); fn.call(t); cache[n] = ImageTexture.create_from_image(t.im)
	return cache[n]
func mao(x: float, y: float, ap: bool) -> void:
	x = roundf(x) - 3; y = roundf(y) + (0 if ap else 3)
	if ap: g.draw_arc(Vector2(x + 3, y), 5, 0, TAU, 20, D.cor("#f4e2ac"), 1)
	for j in 11:
		var l: String = MAO[j]
		for i in 11:
			if l[i] != ".": ret("#14110e" if l[i] == "x" else "#e8dcc0", x + i, y + j, 1, 1)
func placa(w: float, h: float, a: String, b: String, c: String, d: String) -> void:
	ret(a, 0, 0, w, h); ret(c, 0, 0, w, 2); ret(c, 0, 0, 2, h); ret(d, 0, h - 2, w, 2); ret(d, w - 2, 0, 2, h)
	for p in [[4, 4], [w - 7, 4], [4, h - 7], [w - 7, h - 7]]: ret(d, p[0], p[1], 3, 3); ret(b, p[0], p[1], 2, 2); ret(d, p[0], p[1] + 1, 2, 1)
