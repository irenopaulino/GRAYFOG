extends Joguinho
## Quebra-cabeca: girar os fios ate a corrente chegar em todas as lampadas, sem ponta solta
const C := 7; const L := 5; const DX := [[0, -1], [1, 0], [0, 1], [-1, 0]]
var t := []; var r := []; var an := []; var A := {}
func _init() -> void:
	w = 196; h = 132; bt = [["volta", "Recomeçar", func():
		if not fim: embaralha(); cor_(); Som.toca("clac")]]
func embaralha() -> void: r = t.map(func(_q): return 1 + randi() % 3)
func ini() -> void:
	t = []; t.resize(C * L); t.fill(0); var V := {2 * C: 1}; var F := [2 * C]
	while V.size() < C * L:
		var i := F.size() - 1 if randf() < .6 else randi() % F.size(); var q: int = F[i]; var x := q % C; var y := q / C
		var O := range(4).filter(func(d): var a: int = x + DX[d][0]; var b: int = y + DX[d][1]; return a >= 0 and b >= 0 and a < C and b < L and not V.has(b * C + a)); var n := grau(t[q])
		if O.is_empty() or n >= 3:
			F.remove_at(i)
			if F.is_empty():
				for z in V: F.append(z)
			if O.is_empty(): continue
			if n >= 3 and F.size() > 1: continue
		var d: int = O[randi() % O.size()]; var p: int = (y + DX[d][1]) * C + x + DX[d][0]; t[q] |= 1 << d; t[p] |= 1 << (d + 2) % 4; V[p] = 1; F.append(p)
	embaralha(); an = t.map(func(_q): return 0.0); cor_()
func grau(m: int) -> int: return (m & 1) + (m >> 1 & 1) + (m >> 2 & 1) + (m >> 3 & 1)
func demo(q: float) -> Array: return [106, 76, q > .3 and q < .45 or q > .6 and q < .75]
func m(i: int) -> int: var k: int = r[i] % 4; return (t[i] << k | t[i] >> 4 - k) & 15
func cor_() -> void:
	A = {2 * C: 1}; var F := [2 * C]; var sol := 0
	while F.size():
		var q: int = F.pop_back(); var x := q % C; var y := q / C; var k := m(q)
		for d in 4:
			if not k >> d & 1: continue
			var a: int = x + DX[d][0]; var b: int = y + DX[d][1]; var p := b * C + a
			if a < 0 or b < 0 or a >= C or b >= L or not (m(p) >> (d + 2) % 4 & 1): sol += 1; continue
			if not A.has(p): A[p] = 1; F.append(p)
	if A.size() == C * L and not sol: fim = .01; Hist.luz = true; Som.toca("luz"); acaba(1.9, Hist.fecha)
func solta(x: float, y: float, _t: bool) -> void:
	if fim: return
	var a := floori((x - 22) / 24); var b := floori((y - 11) / 22)
	if a < 0 or b < 0 or a >= C or b >= L: return
	var i := b * C + a; var n := A.size(); r[i] += 1; an[i] = 1.0; cor_(); Som.toca("giro")
	if A.size() > n and not fim: Som.toca("faisca")
func passo(dt: float) -> void:
	if fim: fim += dt
	for i in an.size(): an[i] = maxf(0, an[i] - dt * 8)
func des(t_: float) -> void:
	placa(196, 132, "#26332c", "#77848a", "#4b5c51", "#121815"); ret("#0e1312", 20, 9, 172, 114); var zap := int(t_ * 9) % 5 == 0; ret("#c8a03c", 4, 62, 17, 8); ret("#0c0c0c", 7, 64, 3, 4); ret("#0c0c0c", 13, 64, 3, 4)
	for i in C * L:
		var x := i % C * 24 + 22; var y := i / C * 22 + 11; var on := A.has(i); var k := m(i); var cx := x + 11; var cy := y + 10; ret("#1c2422", x, y, 23, 21); ret("#28332f", x, y, 23, 1)
		var c := ("#f0c860" if fim or not zap else "#c8963a") if on else "#6a4630"; var e := 2 if an[i] > 0 else 0
		for q in [["#8a5a1c" if on else "#38241a", 5], [c, 3]]:
			var g_: int = q[1]; var o := g_ >> 1
			for d in 4:
				if not k >> d & 1: continue
				var l := (12 if d % 2 else 11) - e
				if d == 0: ret(q[0], cx - o, cy - l + 1, g_, l)
				elif d == 1: ret(q[0], cx, cy - o, l, g_)
				elif d == 2: ret(q[0], cx - o, cy, g_, l)
				else: ret(q[0], cx - l + 1, cy - o, l, g_)
		if i == 2 * C: ret("#c8a03c", cx - 4, cy - 4, 9, 9); ret("#4a3410", cx - 2, cy - 2, 5, 5)
		elif grau(k) == 1: disco("#fff0b8" if on else "#2c3230", cx, cy, 5); disco("#ffffff" if on else "#4a5450", cx - 1, cy - 1, 2)
		else: disco(c, cx, cy, 2)
