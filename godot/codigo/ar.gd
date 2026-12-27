class_name Ar extends Node2D
## nevoa e folhas desligadas: viravam risco solto que ninguem decifrava
## o ar do lago: poeira no facho, nevoa rasteira, folhas mortas, gotas na agua. tudo em pontos inteiros, na grade do jogo
var frente := false; var t := 0.0; var P: Array[Dictionary] = []; var N: Array[Dictionary] = []; var F: Array[Dictionary] = []; var G: Array[Dictionary] = []; var r := RandomNumberGenerator.new()
func _init(f := false) -> void:
	frente = f; r.seed = 4 if f else 9
	if f:
		for i in 12: P.append({x = r.randf_range(320, 560), y = r.randf_range(170, 235), f = r.randf() * TAU, v = r.randf_range(2, 6), g = 1})
		return
	for i in 40: P.append({x = r.randf_range(318, 580), y = r.randf_range(165, 222), f = r.randf() * TAU, v = r.randf_range(2, 9), g = 1})
	for i in 0: N.append(nev(r.randf_range(340, 760), r.randf_range(122, 170), r.randf_range(50, 130), .13))
	for i in 0: N.append(nev(r.randf_range(-60, 340), r.randf_range(120, 160), r.randf_range(80, 160), .06))
	for i in 0: F.append(fol(r.randf_range(-100, 200)))
	for i in 3: G.append({x = r.randf_range(400, 690), y = r.randf_range(130, 200), t = -r.randf() * 5})
func nev(x: float, y: float, l: float, a: float) -> Dictionary:
	var L := []
	for j in r.randi_range(3, 6): L.append([r.randf_range(-.3, .3), r.randf_range(.35, 1.0)])
	return {x = x, y = y, l = l, a = a, v = r.randf_range(2.5, 7) * (1.6 if frente else 1.0), f = r.randf() * TAU, L = L, m = x < 340 and not frente}
func fol(y: float) -> Dictionary: return {x = r.randf_range(520, 700) if r.randf() < .7 else r.randf_range(20, 340), y = y, f = r.randf() * TAU, v = r.randf_range(11, 19), fim = r.randf_range(196, 262)}
func anda(d: float) -> void: t += d; dt = d; queue_redraw()
var dt := 0.0
func _draw() -> void:
	for n in N:   # nevoa: fiapos deitados, entram e somem devagar
		n.x += n.v * dt
		if n.m and n.x > 330: n.x = -110.0
		elif n.x > 780: n.x = -160.0 if frente else 330.0
		var b: float = n.a * (.55 + .45 * sin(t * .35 + n.f))
		if not frente and not n.m: b *= clampf((n.x - 335) / 70.0, 0, 1)
		if n.m: b *= clampf((320 - n.x) / 60.0, 0, 1) * clampf((n.x + 110) / 60.0, 0, 1)
		b = roundf(b * 60) / 60
		for j in n.L.size():
			var q: Array = n.L[j]; var l: float = n.l * q[1]; var x: float = n.x + q[0] * n.l - l / 2; var y: float = roundf(n.y) + j * (2 if frente else 1)
			var lim := 332.0 if n.m else 2000.0; var ini := -200.0 if frente or n.m else 354.0
			for k in 3: var u := k * l * .14; var a0 := maxf(roundf(x + u), ini); var a1 := minf(roundf(x + l - u), lim); if a1 > a0: draw_rect(Rect2(a0, y, a1 - a0, 2 if frente else 1), Color(.345, .478, .494, b * .7))
	for p in P:   # poeira: so aparece onde a luz do farol bate
		p.x += p.v * dt; p.y += sin(t * .8 + p.f) * 4 * dt
		if p.x > 585: p.x = 319.0; p.y = r.randf_range(182, 198)
		var u: float = clampf((p.x - 318) / 270.0, 0, 1); var hw := 5 + 24 * u; var luz: float = exp(-pow((p.y - 189 - u * 10) / hw, 2)) * pow(1 - u, 5.0) * (.35 + .65 * absf(sin(t * 1.1 + p.f * 3)))
		if luz > .12: draw_rect(Rect2(roundf(p.x), roundf(p.y), p.g, p.g), Color(.96, .82, .45, roundf(minf(1, luz * 1.1) * 6) / 6))
	for i in F.size():
		var f: Dictionary = F[i]; f.y += f.v * dt; f.x += (sin(t * 1.4 + f.f) * 12 - 3) * dt
		if f.y > f.fim + 26: F[i] = fol(-120.0); continue
		var a: float = 1.0 if f.y < f.fim else 1 - (f.y - f.fim) / 26.0; var y: float = roundf(minf(f.y, f.fim)); var x: float = roundf(f.x); var c: Color = Color(.03, .03, .03, a) if f.x > 500 and y < 118 else Color(.416, .298, .157, a)
		if int(t * 5 + f.f * 3) % 3 and f.y < f.fim: draw_rect(Rect2(x, y, 1, 2), c); draw_rect(Rect2(x + 1, y + 1, 1, 1), c)
		else: draw_rect(Rect2(x, y, 3, 1), c)
	for g in G:   # gota na agua: anel que abre e some
		g.t += dt
		if g.t > 1.8: g.t = -r.randf_range(1.5, 6); g.x = r.randf_range(400, 545); g.y = r.randf_range(134, 172)
		elif g.t > 0: var q: float = 2 + g.t * 9; var a: float = roundf((1 - g.t / 1.8) * 5) / 5 * .55; var c := Color(.5, .63, .63, a); var x: float = roundf(g.x); var y: float = roundf(g.y); var m := roundf(q * .5); draw_rect(Rect2(x - m, y - 1 - int(q > 9), m * 2, 1), c); draw_rect(Rect2(x - m, y + 1 + int(q > 9), m * 2, 1), c); draw_rect(Rect2(x - roundf(q), y, 2, 1), c); draw_rect(Rect2(x + roundf(q) - 2, y, 2, 1), c)
