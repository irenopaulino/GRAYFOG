extends Joguinho
## Precisao: so um pino prende por vez. Passar da linha derruba os outros. O mundo nao para.
const N := 5
var c := []; var o := []; var at := -1; var px := 30.0; var err := 0.0
func _init() -> void: w = 220; h = 112
func ini() -> void:
	at = -1; px = 30; err = 0
	if c.size():
		for p in c:
			if not p.ok: p.a = 0.0
		return
	for v in [9, 14, 6, 12, 8]: c.append({f = v + randi() % 4, a = 0.0, ok = false, k = .8 + randf() * .7})
	o = [0, 1, 2, 3, 4]; o.shuffle()
func X(i: int) -> float: return 44 + i * 30
func demo(q: float) -> Array: return [X(o[0]), 92, q > .25 and q < .7]
func vez() -> int:
	for i in o:
		if not c[i].ok: return i
	return -1
func baixa(x: float, y: float) -> void: move(x, y, 0, 0)
func move(x: float, _y: float, _a: float, _b: float) -> void:
	if fim: return
	var b := -1
	for i in N:
		if absf(x - X(i)) < 14: b = i
	if b != at and at >= 0: larga()
	at = b
func solta(_x: float, _y: float, _t: bool) -> void: larga(); at = -1
func larga() -> void:
	if at < 0: return
	var p: Dictionary = c[at]
	if p.ok or p.a < 2: return
	if at == vez():
		if absf(p.a - p.f) <= 1.6:
			p.ok = true; p.a = float(p.f); Som.toca("pino")
			if c.all(func(q): return q.ok): fim = .01; Hist.acha("alcap"); Som.toca("abreTranca"); acaba(1.3, func(): Hist.fecha(); Hist.meta(); Hist.vai("porao", "c"))
	else: Som.toca("clac")
func presos() -> int: return c.filter(func(q): return q.ok).size()
func passo(dt: float) -> void:
	if fim: fim += dt
	if not fim and not Hist.tem("zg") and Pz.mexeu and (Pz.T0 > 9 or presos() > 1): Hist.acha("zg"); Luta.brota(1, -1)
	for i in N:
		var p: Dictionary = c[i]
		if p.ok: continue
		if i == at and Pz.PD != null:
			p.a += (11 + 7 * sin(Pz.T0 * 3.1 * p.k + i) if i == vez() else 26.0) * p.k * dt
			if p.a > p.f + 4.5:
				p.a = 0.0; at = -1; Pz.PD = null; Som.toca("trava"); err = .35
				for k in o.filter(func(q): return c[q].ok).slice(-2): c[k].ok = false
		else: p.a = maxf(0, p.a - 60 * dt)
	err = maxf(0, err - dt)
	if at >= 0: px += (X(at) - px) * minf(1, dt * 18)
func des(t: float) -> void:
	placa(220, 112, "#15181a", "#77848a", "#3b4246", "#08090a"); var v := vez()
	ret("#6a5426", 22, 14, 170, 34); ret("#8d7236", 22, 14, 170, 2); ret("#4a3a1a", 22, 46, 170, 2); var gi := minf(6, fim * 9) / 3
	ret("#8a6e34", 22, 49 + gi, 170, 40); ret("#b2914a", 22, 49 + gi, 170, 2); ret("#5a4620", 22, 87 + gi, 170, 3); ret("#120f0b", 22, 74 + gi, 176, 9)
	for i in N:
		var x := X(i); var p: Dictionary = c[i]; var tr := sin(t * 38) * .7 if i == v and not fim and p.a < 1 else 0.0; var b: float = 74 - p.a + tr; var corte: float = b - (28 - p.f); ret("#0f0c09", x - 5, 16, 10, 59 + gi); var m := corte - 13
		for k in 7: ret("#9aa6aa", x - 4 + k % 2, 17 + (m - 18) * k / 6, 7, 1)
		ret("#8a9698", x - 4, m, 8, 13); ret("#c2ccce", x - 4, m, 2, 13); ret("#4a5458", x + 3, m, 1, 13); ret("#d6b04a" if p.ok else "#b06a34", x - 4, corte, 8, b - corte); ret("#f4e2a0" if p.ok else "#d08a4c", x - 4, corte, 2, b - corte); ret("#120f0b", x - 4, corte - .5, 8, 1); ret("#e8d8a0", x - 3, b, 6, 1)
	ret("#d0402f" if err > 0 else "#f0e2b0", 18, 47.5, 178, 1)
	var y := 80.0
	if at >= 0: y = 77 - (float(c[at].f) if c[at].ok else c[at].a) * .98
	reta("#c8d2d4", 204, 82, px + 4, 84, 2); reta("#c8d2d4", px + 4, 84, px, minf(84, y + 1), 2); ret("#3c2719", 200, 78, 20, 8); reta("#77848a", 198, 94, 150, 90, 2)
