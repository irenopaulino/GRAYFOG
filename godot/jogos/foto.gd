extends Joguinho
## Quebra-cabeca: a foto rasgada. Arrastar encaixa, tocar gira
var p := []; var seg := false; var fg := {}
func _init() -> void: w = 270; h = 128
func ini() -> void:
	seg = false
	if p.size(): return
	for i in 12: p.append({i = i, r = randi() % 4, x = 0.0, y = 0.0, ok = false})
	p.shuffle()
	for k in 12: p[k].x = 170.0 + k % 4 * 26 - (2 if k % 4 > 1 else 0); p[k].y = 20.0 + k / 4 * 42
func demo(q: float) -> Array:
	var a: Dictionary = p[0]
	for b in p:
		if not b.ok: a = b; break
	return [a.x, a.y, q > .12 and q < .2 or q > .3 and q < .38] if q < .45 else [passa((q - .5) * 2.6, a.x, 60), passa((q - .5) * 2.6, a.y, 60), q > .5]
func alvo(i: int) -> Vector2: return Vector2(8 + i % 4 * 35 + 17.5, 11 + i / 4 * 35 + 17.5)
func baixa(x: float, y: float) -> void:
	if fim: return
	var b := -1
	for i in 12:
		if not p[i].ok and absf(p[i].x - x) < 17 and absf(p[i].y - y) < 17: b = i
	if b >= 0: var a = p.pop_at(b); p.append(a); seg = true; Som.toca("papel")
func move(_x: float, _y: float, dx: float, dy: float) -> void:
	if seg: p[11].x = clampf(p[11].x + dx, 10, 260); p[11].y = clampf(p[11].y + dy, 10, 118)
func solta(_x: float, _y: float, toque: bool) -> void:
	if not seg: return
	seg = false; var a: Dictionary = p[11]
	if toque: a.r = (a.r + 1) % 4; Som.toca("papel")
	var v := alvo(a.i)
	if a.r == 0 and H2(a.x - v.x, a.y - v.y) < 7:
		a.x = v.x; a.y = v.y; a.ok = true; Som.toca("encaixa"); p.pop_back(); p.push_front(a)
		if p.all(func(q): return q.ok): fim = .01; Som.toca("pega"); acaba(1.7, func(): Hist.acha("montada"); Hist.abre("pedras"))
func passo(dt: float) -> void:
	if fim: fim += dt
func des(_t: float) -> void:
	g.draw_texture(fig(fg, "f", 270, 128, func(T):
		T.ret("#2c2018", 0, 0, 270, 128)
		for i in 60: T.ret("#33261c" if i % 2 else "#241a13", (i * 61) % 270, (i * 37) % 128, 14, 1)
		T.ret("#1a120d", 7, 10, 142, 107); T.ret("#211812", 8, 11, 140, 105)), Vector2.ZERO)
	var tx := D.tex("pecas"); var S := [Vector2(1, 1), Vector2(1, -1), Vector2(-1, -1), Vector2(-1, 1)]
	for a in p:
		g.draw_set_transform(Vector2(roundf(a.x), roundf(a.y)), a.r * PI / 2)
		if not a.ok: g.draw_texture_rect_region(tx, Rect2(Vector2(-24, -24) + S[a.r], Vector2(48, 48)), Rect2(a.i * 48, 48, 48, 48), Color(1, 1, 1, .45))
		g.draw_texture_rect_region(tx, Rect2(-24, -24, 48, 48), Rect2(a.i * 48, 0, 48, 48))
	g.draw_set_transform(Vector2.ZERO)
	if fim: g.draw_texture(D.tex("foto"), Vector2(8, 11))
