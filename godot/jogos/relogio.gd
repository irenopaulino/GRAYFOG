extends Joguinho
## Quebra-cabeca: ligar a mola aos ponteiros com as engrenagens achadas pela casa
const M := {x = 24.0, y = 84.0, r = 12}
const PO := {x = 180.0, y = 38.0, r = 14}
const G := [8, 10, 12, 14, 17, 20, 11]
const P := [[47, 90], [64, 63], [96, 53], [123, 38], [149, 46], [165, 54], [112, 95], [45, 65], [43, 102], [141, 75], [55, 64], [21, 23]]
const B := [[217, 16], [240, 16], [268, 18], [221, 43], [258, 52], [230, 86], [268, 92]]
const LATAO := ["#5a4220", "#a98242", "#d6b46c"]; const FERRO := ["#4a3018", "#8f6432", "#c08e50"]; const ZINCO := ["#3b4246", "#77848a", "#aab6ba"]
var p := []; var gi := 0.0; var ok := false; var seg := -1; var sg := {}; var n := 0; var k0 := 0; var treme := 0.0; var sPO := 0
func _init() -> void:
	w = 290; h = 112; bt = [["volta", "Recomeçar", func():
		if not ok: p = [-1, -1, -1, -1, -1, -1, -1]; liga(); Som.toca("clac")]]
func falta(i: int) -> bool: return i == 5 and not Hist.tem("e1") or i == 4 and not Hist.tem("e2") or i == 3 and not Hist.tem("e3")
func ini() -> void:
	if p.is_empty(): p = [-1, -1, -1, -1, -1, -1, -1]
	seg = -1; ok = false; liga()
func demo(q: float) -> Array: return [passa((q - .2) * 2, 217, 64), passa((q - .2) * 2, 16, 63), q > .15 and q < .75]
func onde(i: int) -> Array:
	if i == seg: return [Pz.PD.p.x, Pz.PD.p.y] if Pz.PD else [0, 0]
	return P[p[i]] if p[i] >= 0 else B[i]
func baixa(x: float, y: float) -> void:
	if ok: return
	var m := 1e9; var b := -1
	for i in 7:
		if falta(i): continue
		var a := onde(i); var d := H2(a[0] - x, a[1] - y)
		if d < maxf(G[i], 9) and d < m: m = d; b = i
	if b >= 0: seg = b; p[b] = -1; Som.toca("pegaMetal"); liga()
func rodas() -> Array:
	var N := []
	for j in 7:
		if p[j] >= 0: N.append({x = float(P[p[j]][0]), y = float(P[p[j]][1]), r = G[j], j = j, s = 0})
	return N
func solta(x: float, y: float, _t: bool) -> void:
	var i := seg
	if i < 0: return
	seg = -1; var m := 9.0; var b := -1
	for k in P.size():
		var d := H2(P[k][0] - x, P[k][1] - y)
		if d < m and not p.has(k): m = d; b = k
	if b >= 0:
		var bate := false
		for q in [M, PO] + rodas():
			if H2(q.x - P[b][0], q.y - P[b][1]) < q.r + G[i] - .8: bate = true
		if bate: Som.toca("trava"); treme = .3
		else: p[i] = b; Som.toca("encaixa")
	else: Som.toca("clac")
	liga()
func liga() -> void:
	var a0 := {x = M.x, y = M.y, r = M.r, s = 1, j = -1}; var pt := {x = PO.x, y = PO.y, r = PO.r, s = 0, j = -2}; var N := [a0] + rodas() + [pt]; var F := [a0]
	while F.size():
		var a: Dictionary = F.pop_back()
		for b in N:
			if b.j != a.j and not b.s and absf(H2(a.x - b.x, a.y - b.y) - a.r - b.r) <= .8:
				b.s = -a.s
				if b.j != -2: F.append(b)
	sg = {}; n = 0
	for q in N:
		if q.j >= 0: sg[q.j] = q.s
		n += int(q.s != 0)
	sPO = pt.s
	if pt.s and not ok:
		ok = true; Som.toca("relogio")
		acaba(2.6, func(): Hist.acha("chaveA"); Hist.fecha(); Hist.fala("Relógio", "O fundo se abriu. Tem um jogo de gazuas."); Hist.dep = Luta.brota.bind(2, 1))
func passo(dt: float) -> void:
	gi += dt * (16 if ok else 7); treme = maxf(0, treme - dt); var k := int(gi / 8)
	if k != k0: k0 = k; Som.dente(n)
func eng(x: float, y: float, r: int, s: int, C: Array) -> void:
	var q := roundi(r * 1.15); var a0 := fmod(s * gi / r, TAU); x = roundf(x); y = roundf(y)
	for i in q:
		var a := a0 + i * TAU / q
		for t in [r - 2, r, r + 1]: ret(C[0], x + cos(a) * t - 1, y + sin(a) * t - 1, 2, 2)
	disco(C[0], x, y, r - 1); disco(C[1], x, y, r - 2)
	if r > 9:
		var m := roundi(r * .62); disco(C[0], x, y, m); disco("#171310", x, y, m - 1)
		for i in 4: reta(C[1], x, y, x + cos(a0 + i * TAU / 4) * r * .62, y + sin(a0 + i * TAU / 4) * r * .62, 2)
	disco(C[2], x, y, 2); ret("#17120e", x, y, 1, 1)
func des(t: float) -> void:
	placa(204, 112, "#1d1712", "#6a5230", "#4a3822", "#0e0b08")
	for i in 40: ret("#241d16", 8 + (i * 47) % 190, 8 + (i * 31) % 98, 6 + i % 9, 1)
	ret("#14110e", 204, 0, 86, 112); ret("#2b231b", 204, 0, 1, 112)
	for q in P: disco("#0c0a08", q[0] + 1, q[1] + 1, 2); disco("#8a9698", q[0], q[1], 1)
	eng(M.x, M.y, M.r, 1, ZINCO)
	for i in 26: var q := gi / 9 + i * .5; ret("#c8d2d4", M.x + cos(q) * (1 + i * .27), M.y + sin(q) * (1 + i * .27), 1, 1)
	disco("#c4b896", PO.x, PO.y, 24); disco("#a89c7c", PO.x, PO.y, 22); disco("#c4b896", PO.x, PO.y, 21)
	for i in 12: var e := 1 if i % 3 else 2; ret("#3a2c20", PO.x + sin(i * TAU / 12) * 19 - .5, PO.y - cos(i * TAU / 12) * 19 - .5, e, e)
	eng(PO.x, PO.y, PO.r, sPO, ZINCO); var u := gi / 22 if ok else 0.0
	reta("#17120f", PO.x, PO.y, PO.x + sin(u) * 18, PO.y - cos(u) * 18, 2); reta("#17120f", PO.x, PO.y, PO.x + sin(4.7 + u / 12) * 11, PO.y - cos(4.7 + u / 12) * 11, 2)
	for i in 7:
		if i == seg: continue
		var r: int = G[i]
		if falta(i):
			var k := roundi(r * 1.6); var c := "#d0503c" if sin(t * 4) > 0 else "#8a3428"; disco("#0a0807", B[i][0], B[i][1], r - 1)
			for j in range(0, k, 2):
				for q in 5: var a := (j + q / 5.0) * TAU / k; ret(c, B[i][0] + cos(a) * r, B[i][1] + sin(a) * r, 1, 1)
			continue
		var o := onde(i); eng(o[0], o[1], r, sg.get(i, 0) if p[i] >= 0 else 0, LATAO if i % 2 else FERRO)
	if seg >= 0: var o := onde(seg); eng(o[0], o[1], G[seg], 0, LATAO if seg % 2 else FERRO)
	if treme > 0: g.draw_rect(Rect2(1, 1, 202, 110), D.cor("#b8382c"), false, 2)
