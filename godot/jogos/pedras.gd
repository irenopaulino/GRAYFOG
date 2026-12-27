extends Joguinho
## A foto montada mostra quais pedras apertar e em que ordem
const PEDRA := [[101.5, 24, 8, 11], [48.5, 89.5, 10, 9], [78.5, 60, 17, 8], [119.5, 83, 9, 11], [55.5, 24, 7, 11], [37.5, 83, 9, 11], [109, 89.5, 10, 9], [78, 36, 17, 7], [37.5, 97.5, 9, 9]]
var o := []; var ver := false; var pg := []; var err := 0.0
func _init() -> void: w = 176; h = 134; bt = [["foto", "Ver a foto", func(): ver = not ver; Som.toca("papel")]]
func ini() -> void: o = []; ver = false; pg = []; err = 0
func demo(q: float) -> Array: return [88, 70, q > .35 and q < .6]
func solta(x: float, y: float, _t: bool) -> void:
	if fim or err > 0: return
	if ver: ver = false; Som.toca("papel"); return
	var b := -1
	for i in PEDRA.size():
		var p: Array = PEDRA[i]
		if absf(p[0] - x + 18) <= p[2] / 2.0 + 1 and absf(p[1] - y + 14.5) <= p[3] / 2.0 + 1: b = i
	if b < 0 or o.has(b): Som.toca("clac"); return
	o.append(b); Som.toca("pedra")
	for i in 9: pg.append({x = PEDRA[b][0] + 18.0, y = PEDRA[b][1] + 14.0, a = D.R(-14, 14), b = D.R(-10, 8), v = .6})
	if o.size() == 5:
		if o == [0, 1, 2, 3, 4]: fim = .01; Som.toca("abreTranca"); acaba(1.3, func(): Hist.acha("chaveE"); Hist.vem = ["corredor", 2, 1]; Hist.fecha(); Hist.fala("Lareira", "Atrás da pedra tem uma chave."))
		else: err = .8; Som.toca("trava")
func passo(dt: float) -> void:
	if fim: fim += dt
	if err > 0:
		err -= dt
		if err <= 0: o = []
	for p in pg: p.v -= dt; p.x += p.a * dt; p.y += p.b * dt; p.b += 70 * dt
	pg = pg.filter(func(p): return p.v > 0)
func des(_t: float) -> void:
	ret("#0d0e10", 0, 0, 176, 134); g.draw_texture(D.tex("lareira"), Vector2(18, 14))
	for i in o:
		var p: Array = PEDRA[i]; var x: float = 18 + p[0] - p[2] / 2.0; var y: float = 14 + p[1] - p[3] / 2.0
		g.draw_rect(Rect2(x, y, p[2], p[3]), Color(.024, .024, .031, .62)); ret("#08080a", x, y, p[2], 2); ret("#b8332a" if err > 0 else "#c79a50", x, y + p[3] - 1, p[2], 1)
	for p in pg: ret("#a59a84", p.x, p.y, 1, 1)
	if ver: ret("#08080acc", 0, 0, 176, 134); ret("#d8d0b8", 15, 11, 146, 111); g.draw_texture(D.tex("foto"), Vector2(18, 14))
