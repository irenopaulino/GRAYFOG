extends Node
## Fischer, zumbis, tiro, faca-lanterna e sangue. Medidas na escala do corpo (a tela usa 1,5x).
const PENTE := 8
const TUBO := 5       # cartuchos dentro da escopeta
const CHUMBO := 9     # chumbos por tiro
const ZQT := [.16, .17, .16, .16, .24]
const CAI := {"cai": [.055, .05, .05, .05, .05, .045, .045, .04, .04, .05, .06, .075], "cabeca": [.028, .035, .045, .05, .05, .05, .05, .05, .045, .045, .055, .07], "perna": [.04, .045, .055, .06, .06, .065, .06, .055, .055, .05, .05, .055, .06], "dobra": [.05, .055, .07, .09, .08, .07, .065, .06, .055, .055, .05, .055, .06]}
const DOR := {"peito": .062, "barriga": .075}
const CORJ := ["#4c1214", "#3c0f12", "#5e191a", "#2e0c0f", "#360e11"]

class Heroi:
	var x := 300.0; var y := 172.0; var d := 1
	var st := "par"; var g := 0.0; var f := 0.0; var u := 0.0; var a := 0; var tp := 0.0; var k := 0; var ux := 0.0; var uy := 0.0; var v := 0.0; var vy := 0.0
	var m := ""; var tm := 0.0; var hp := 6; var pente := 8; var res := 8; var inv := 0.0; var ox := 150.0; var oy := -66.0; var nm := 9; var coice := 0.0; var arma := 0; var pc := 0; var rc := 0   # arma: 0 pistola, 1 escopeta
	var fm := .27; var vx := 0.0; var anda2 := false; var gid := 0; var r := 0; var risco = null; var livrou := false
class Zumbi:
	var x: float; var y: float; var d: int; var a := "walk"; var t := 0.0; var tq := 0.0; var f := 0; var n := "cai"; var hp := 3; var cd := .5; var ger: float; var vel: float; var fase: float
	var vx := 0.0; var vy := 0.0; var ent := 0; var fl := 0.0; var fer := 0; var gt := .3; var poca := false; var hit := false; var desv := 0.0; var dl := 1; var ult := -1; var alt := 0.0; var va := 0.0; var voa := false; var jog := false; var rast := 0.0   # alt: altura do voo quando a escopeta joga longe
	var B: Node2D; var S: Node2D
class Grao:
	var x: float; var y: float; var z: float; var vx := 0.0; var vz := 0.0; var c: Color; var s := 1; var v: float; var g := false; var sg := false

var h := Heroi.new()
var zs: Array = []
var part: Array = []
var T := {}
var corre := false; var atk := -1.0; var fila := false; var mirT := false; var mirM := false; var pede := false; var recp := false
var dedo = null; var laz = null            # dedo que anda, dedo que arrasta o laser
var rato := Vector2.ZERO; var ratoOn := false
var clar := 0.0; var fogo := Vector2.ZERO; var tremor := 0.0; var pausa := 0.0; var gid := 0; var falha := 0.0
var ensinou := false

func novoHeroi() -> void:
	h = Heroi.new(); part.clear(); mirT = false; corre = false; pede = false; fila = false; recp = false; atk = -1; falha = 0; clar = 0; tremor = 0
func vivos() -> int:
	var n := 0
	for z in zs: n += int(z.a != "die")
	return n
func tecla(a: int, b := 0) -> bool: return T.get(a, false) or T.get(b, false)
func cheia() -> int: return TUBO if h.arma else PENTE
func carga() -> int: return h.pc if h.arma else h.pente
func reserva() -> int: return h.rc if h.arma else h.res
func troca(a: int) -> void:
	if a == h.arma or a == 1 and not Hist.tem("esc"): return
	h.arma = a; h.coice = 0; Som.toca("bomba" if a else "saca")
	if h.m in ["mira", "tiro", "rec", "saca"]: modo("saca")
	if not ratoOn: h.oy = altura()
func altura() -> float: return D.CN[47][1] + D.OY if h.arma else -66.0   # a escopeta comeca reta, na altura do cano
func quer() -> bool: return mirT or mirM or tecla(KEY_I, KEY_C)
func toca1() -> void:
	Som.liga()
	if h.m == "morre" and h.tm > 1.3: volta()
func ataca() -> void:
	toca1()
	if quer(): pede = true
	elif atk < 0: fila = true
func solta() -> void: T.clear(); dedo = null; laz = null; mirM = false; pede = false; fila = false
func modo(m: String) -> void: h.m = m; h.tm = 0; atk = -1; h.st = "par"; h.v = 0
func apaga() -> void: falha = 1.9; Som.apaga()

func novoZ(x: float, y: float, d: int, e: int) -> Zumbi:
	var z := Zumbi.new(); z.x = x; z.y = y; z.d = d; z.ent = e; z.ger = D.R(1, 3); z.vel = D.R(31, 37); z.fase = randf(); Mundo.nasce(z); return z
func poe(x: float, y: float) -> void: zs.append(novoZ(x, y, -1 if x > h.x else 1, 0))
func brota(n: int, l: int) -> void:
	apaga(); Som.toca("susto")
	for i in n: zs.append(novoZ(462 + i * 34 if l > 0 else 8 - i * 34, 163 + (3 if i % 2 else 0), -l, l))
	Som.toca("porta")
func volta() -> void:   # morrer volta para a porta do comodo, com tudo que ja foi achado
	h.x = Hist.pos[0]; h.y = Hist.pos[1]; h.d = Hist.pos[2]; h.hp = 6; h.inv = 2; modo(""); h.tp = 0
	if h.pente + h.res < 8: h.pente = 8
	var N := []
	for z in zs:
		if z.a == "die": z.B.queue_free(); z.S.queue_free()
		else: N.append(z)
	zs = N; guarda(N)
	for i in zs.size():
		var z: Zumbi = zs[i]
		z.x = clampf(330 + i * 26 if h.x < 230 else 130 - i * 24, 70, 400); z.y = 150 + i % 3 * 14; z.ent = 0; z.a = "walk"; z.t = 0; z.f = 0; z.cd = 1
	part.clear(); mirT = false; pede = false; fila = false; recp = false; UI.morreu(false)

func guarda(N: Array) -> void: Hist.guardaZ[Hist.k] = N   # o comodo nao pode lembrar de corpo ja removido
func passagem(x: float, y: float) -> bool:
	var C: Dictionary = Hist.CASA[Hist.k]
	return y >= 147 and y <= 177 and (C.has("d") and x > 300 and x < 470 or C.has("e") and x < 150 and x > 0)
func livre(x: float, y: float, z := false) -> bool:
	if Hist.lago(): return y >= 148 and y <= 192 and x >= 40 and x <= 444 and Mundo.lago.cabe(x * 1.5, y * 1.5)
	if not z and passagem(x, y) and (x > 400 or x < 62): return true
	return y >= 136 and y <= 206 and x >= 52 + (206 - y) * .42 - 14 and x <= 418 - (206 - y) * .42 + 22 and not (Hist.k == "sala" and x > 112 and x < 174 and y > 140 and y < 159)
func tab(A: Array, u: float) -> float:
	var L := A.size() - 1; u = clampf(u, 0, 1) * L; var i := mini(L - 1, int(u)); return A[i] + (A[i + 1] - A[i]) * (u - i)
func andado(A: Array, o: float, n: float) -> float: return tab(A, 1) - tab(A, o) + tab(A, n - 1) if n >= 1 else tab(A, n) - tab(A, o)

func passo(dt: float) -> void:
	var vx := float(tecla(KEY_RIGHT, KEY_D)) - float(tecla(KEY_LEFT, KEY_A)); var vy := float(tecla(KEY_DOWN, KEY_S)) - float(tecla(KEY_UP, KEY_W))
	if dedo != null and dedo.v.length() > 12: var q: Vector2 = dedo.v.normalized(); vx = q.x; vy = q.y
	if luta(dt, vx, vy): return
	if atk >= 0:
		if h.vy:
			var y: float = h.y + h.vy * dt
			if livre(h.x, y): h.y = y
			h.vy *= exp(-14 * dt)
		var a0 := atk; atk += dt / .031
		if a0 < 3.4 and atk >= 3.4: Som.toca("golpe")
		if atk >= 4.8 and atk < 9.5: corta()
		if h.v > 2:
			var nx: float = h.x + h.v * dt * h.d
			if livre(nx, h.y): h.x = nx
			h.v *= exp(-14 * dt)
		if atk >= 14: atk = -1; h.tp = 0
		else: return
	var m := sqrt(vx * vx + vy * vy)
	if m > 1: vx /= m; vy /= m
	var co: bool = (corre or tecla(KEY_SHIFT)) and Hist.k != "kit" and absf(vx) > .3
	if fila:
		h.v = 0.0 if h.st == "par" or h.st == "fre" else 95.0 if (float(h.a) if h.st == "arr" else h.g) > .5 else 25.0
		h.st = "par"; fila = false; atk = 0; gid += 1; h.gid = gid; h.vy = 0
		var b: Zumbi = null; var mm := 82.0
		for z in zs:
			if z.a == "die": continue
			var dd: float = absf(z.x - h.x) + (0.0 if D.sinal(z.x - h.x) == h.d else 12.0)
			if dd < mm and absf(z.y - h.y) < 24: mm = dd; b = z
		if b: h.d = 1 if b.x >= h.x else -1; h.v = maxf(h.v, clampf(absf(b.x - h.x) - 30, 0, 44) * 14); h.vy = clampf(b.y - h.y, -16, 16) * 14
		return
	var al := func(a: bool) -> float: return D.MV["frer0" if a else "frew0"].d[-1] + (D.MV["arrr" if a else "arrw"].d[-1] if h.st == "par" else 0.0) + 3.0
	if co and not livre(h.x + D.sinal(vx) * al.call(true), h.y): co = false
	var a1: float = al.call(false)
	if vx and not livre(h.x + D.sinal(vx) * a1, h.y): vx = 0
	if vy and not livre(h.x, h.y + D.sinal(vy) * a1 / 1.8 * minf(1, absf(vy) + .2)): vy = 0
	var q := vx != 0 or vy != 0; var vira: bool = absf(vx) > .15 and D.sinal(vx) != h.d; var ds := 0.0
	if q and (vira or h.st == "fre"): h.st = "par"
	if h.st == "arr" and not h.a and co: h.st = "par"
	if h.st == "par":
		h.tp += dt
		if q:
			if vira: h.d = D.sinal(vx)
			h.st = "arr"; h.a = int(co); h.u = 0; h.ux = vx; h.uy = vy
	if h.st != "par" and q:
		var n := sqrt(vx * vx + vy * vy); var k := 1 - exp(-12 * dt); h.ux += (vx / n - h.ux) * k; h.uy += (vy / n - h.uy) * k
	if h.st == "arr":
		var M: Dictionary = D.MV["arrr" if h.a else "arrw"]; var o: float = h.u; h.u += dt / M.t; ds = tab(M.d, h.u) - tab(M.d, o)
		if h.u >= 1: h.st = "cic"; h.f = 0.0 if h.a else .5; h.g = h.a
	elif h.st == "cic":
		h.g = clampf(h.g + (1 if co or not q and h.g > .5 else -1) * dt / .12, 0, 1)
		var W: Dictionary = D.MV.walk; var R: Dictionary = D.MV.run; var o: float = h.f; h.f += dt / (W.t + (R.t - W.t) * h.g)
		if int(o * 2) != int(h.f * 2): Som.passo()
		ds = andado(W.d, o, h.f) * (1 - h.g) + andado(R.d, o, h.f) * h.g
		if not q: h.st = "fre"; h.a = int(h.g > .5); h.k = roundi(h.f * 8) % 8; h.u = 0
		h.f = fmod(h.f, 1)
	elif h.st == "fre":
		var M: Dictionary = D.MV[("frer" if h.a else "frew") + str(h.k)]; var o: float = h.u; h.u += dt / M.t; ds = tab(M.d, h.u) - tab(M.d, o)
		if h.u >= 1: h.st = "par"; h.tp = 0
	if ds:
		var nx: float = h.x + ds * h.ux; var ny: float = h.y + ds * h.uy / 1.8
		if livre(nx, h.y): h.x = nx
		if livre(h.x, ny): h.y = ny

# ---------- sangue
func grao(x: float, y: float, z: float, vx: float, vz: float, c: Color, s: int, v: float, g := false, sg := false) -> void:
	var p := Grao.new(); p.x = x; p.y = y; p.z = z; p.vx = vx; p.vz = vz; p.c = c; p.s = s; p.v = v; p.g = g; p.sg = sg; part.append(p)
func sangue(x: float, y: float, al: float, d: int, n: int) -> void:
	for i in n:
		var k := randf(); var v := -D.R(15, 90) if k < .15 else D.R(30, 320 if k > .8 else 200)
		grao(x * 1.5 + D.R(-4, 4), y * 1.5 + D.R(-4, 7), al + D.R(-9, 9), d * v, D.R(-30, 225 if k > .7 else 140), D.cor(CORJ[randi() % 5]), 4 if k > .93 else 3 if k > .6 else 2 if k > .25 else 1, 3, true, true)
func po(x: float, y: float, n: int) -> void:
	for i in n: grao(x * 1.5 + D.R(-14, 14), y * 1.5, 1, D.R(-26, 26), D.R(4, 22), D.cor("#8a7458"), 1, .35)

# ---------- mira
func cano(n: int, an: Array, kk: int) -> Vector2: var c: Array = D.CN[n + kk + (38 if h.arma else 0)]; return Vector2(h.x * 1.5 + h.d * (c[0] + an[0] + D.OX), h.y * 1.5 + c[1] + an[1] + D.OY)
func laser() -> Dictionary:
	var X: float = h.x * 1.5; var Y: float = h.y * 1.5; var alvo := Vector2(X + h.ox, Y + h.oy - h.coice); var an: Array = D.AN[int(h.fm * 24) % 24] if h.anda2 else [0, 0]; var kk := 19 if h.m == "tiro" and (h.tm > .04 and h.tm < .16 if h.arma else h.tm < .07) else 0
	var ang := func(n: int) -> float:
		var c := cano(n, an, kk)
		if c.distance_to(alvo) > 30 and (alvo.x - c.x) * h.d > 14: return rad_to_deg(atan2(c.y - alvo.y, (alvo.x - c.x) * h.d))
		return rad_to_deg(atan2(Y + D.OMB[1] + an[1] + D.OY - alvo.y, maxf(6, (alvo.x - (X + h.d * (D.OMB[0] + an[0] + D.OX))) * h.d)))
	var me := 1e9; var n: int = h.nm
	for i in 19:
		var er: float = absf(clampf(ang.call(i), -47, 47) - (45 - 5 * i)) - (.8 if i == h.nm else 0.0) - (3.0 if i == 9 and h.arma else 0.0)   # a escopeta fica reta nos desvios pequenos
		if er < me: me = er; n = i
	var fo := 5.6 if n == 9 and h.arma else 3.2; h.nm = n; var o := cano(n, an, kk); var e := deg_to_rad(clampf(clampf(ang.call(n), -47, 47), 45 - 5 * n - fo, 45 - 5 * n + fo)); var u := Vector2(cos(e) * h.d, -sin(e)); var piso := minf(maxf(Y + 10, alvo.y + 4), 316)
	return raio(o, u, piso)
func raio(o: Vector2, u: Vector2, piso: float, fora := []) -> Dictionary:
	var V := zs.filter(func(z): return z.a != "die" and not z in fora); V.sort_custom(func(a, b): return a.y > b.y); var t := 0
	while t < 900:
		var p := o + u * t
		if p.x < 36 or p.x > 658 or p.y < 0: break
		if p.y > piso: return {o = o, p = p, chao = true, z = null}
		for z in V:
			if absf(p.x - z.x * 1.5) > 95: continue
			var a := toca(z, p)
			if a == "": continue
			if a == "braco":
				a = "peito"
				for i in range(2, 46, 2):
					var b := toca(z, p + u * i)
					if b != "" and b != "braco": a = b; break
			return {o = o, p = p, z = z, parte = a, chao = false}
		t += 1
	return {o = o, p = o + u * t, chao = false, z = null}
func noChao(z: Zumbi) -> bool: return (z.a == "die" or z.a == "derr" or z.a == "ergue") and z.f > 8
func qz(z: Zumbi) -> int:
	var N: Array = D.ZN[z.n if z.a in ["die", "derr", "ergue", "hurt"] else z.a]
	if z.a == "walk" or z.a == "idle": return N[0] + z.f % int(N[1])
	if z.a == "atk": return N[0] + mini(9, z.f * 2 + (1 if z.t > ZQT[mini(4, z.f)] / 2 else 0))
	return N[0] + clampi(z.f, 0, N[1] - 1)
func toca(z: Zumbi, p: Vector2) -> String:
	var q := qz(z); var X := roundi((p.x - z.x * 1.5) * z.d - D.OX); var Y := roundi(p.y - z.y * 1.5 - D.OY); var b: PackedInt32Array = D.zP[q]; var c := X - b[0]; var r := Y - b[1]
	if c < 0 or r < 0 or c >= b[2] or r >= b[3]: return ""
	var m := D.zmat[b[6] + r * b[2] + c]
	if not m: return ""
	var k: Array = D.ZC[q]; var pe: bool = q < D.ZN.cai[0]
	if Vector2(X - k[0], Y - k[1]).length() < 11: return "cabeca"
	if pe and Y > k[1] + 58: return "perna"
	if m == 1: return "braco"
	if m in [5, 6, 10, 12]: return "barriga" if pe and Y < k[1] + 50 else "perna"
	return "barriga" if Y > k[1] + 23 else "peito"
func fere(z: Zumbi, n: int, p: String, em: Vector2, faca: bool) -> void:
	z.hp -= n; z.fl = .05; var mor := z.hp <= 0; var ch := z.a == "derr" or z.a == "ergue"
	if not ch: z.d = 1 if h.x > z.x else -1
	z.vx = 0.0 if ch else h.d * (170.0 if p == "cabeca" else (135.0 if mor else 95.0) if p == "peito" else (70.0 if faca else 35.0) if p == "barriga" else 15.0)
	z.vy = 0; z.fer += 1; z.gt = .3
	if faca: Som.toca("bateLan")
	var al := z.y * 1.5 - em.y; sangue(em.x / 1.5, z.y, al, h.d, 56 if p == "cabeca" else 40 if mor else 26 if faca else 28)
	if not faca: sangue(em.x / 1.5, z.y, al, -h.d, 7)
	Som.toca("acerta"); pausa = .1 if p == "cabeca" else .09 if faca else .055; tremor = maxf(tremor, 5 if mor else 3)
	if mor:
		z.a = "die"
		if not ch: z.n = p if p == "cabeca" or p == "perna" else "dobra" if p == "barriga" else "cai"; z.t = 0; z.tq = 0; z.f = 0
		Som.gemido(.12 if p == "cabeca" else .35)
	elif ch: pass
	elif p == "perna": z.a = "derr"; z.n = "perna"; z.t = 0; z.tq = 0; z.f = 0; Som.gemido(.35)
	else: z.a = "hurt"; z.n = "barriga" if p == "barriga" else "peito"; z.t = 0; z.f = 1; Som.gemido(.15)
func corta() -> void:
	for z in zs:
		if z.a == "die" or z.ult == h.gid: continue
		var dx: float = (z.x - h.x) * h.d
		if dx > -12 and dx < 47 and absf(z.y - h.y) < 18: z.ult = h.gid; fere(z, 1, "barriga", Vector2(z.x * 1.5 - h.d * 6, z.y * 1.5 - (10 if noChao(z) else 62)), true)
## escopeta: nove chumbos em leque. Quem leva de perto sai voando; metade dos chumbos atravessa e pega quem vem atras
func escopeta() -> void:
	if h.pc <= 0: Som.toca("seco"); recp = true; return
	h.pc -= 1; var L := laser(); modo("tiro"); Som.toca("escopeta", 1.0, D.R(.96, 1.04)); clar = .13; fogo = L.o; tremor = 9; h.r = -1; pausa = .05   # primeiro o fogo, com a arma reta; o coice vem depois
	var u: Vector2 = (L.p - L.o).normalized(); var piso := minf(maxf(h.y * 1.5 + 10, h.y * 1.5 + h.oy + 26), 316); var c: Array = D.CN[h.nm + 57]; var fios := []; var M := {}
	if u == Vector2.ZERO: u = Vector2(h.d, 0)
	for i in CHUMBO:
		var v := u.rotated(deg_to_rad((i - 4) * 1.5 + D.R(-.7, .7))); var fora := []; var fim: Vector2
		for passa in 2:
			var A := raio(L.o, v, piso, fora); fim = A.p
			if A.z:
				if not M.has(A.z): M[A.z] = {n = 0, cab = 0, parte = A.parte, p = A.p}
				M[A.z].n += 1; M[A.z].cab += int(A.parte == "cabeca")
				if i == 4: M[A.z].parte = A.parte; M[A.z].p = A.p
				fora.append(A.z)
				if i % 2 == 0: continue
			elif A.chao: po(A.p.x / 1.5, A.p.y / 1.5, 3)
			break
		fios.append(fim)
	h.risco = {o = L.o, p = L.p, c = Vector2(h.x * 1.5 + h.d * (c[0] + D.OX), h.y * 1.5 + c[1] + D.OY), v = .1, fios = fios}
	for i in 16: grao(L.o.x + h.d * D.R(0, 14), h.y * 1.5, h.y * 1.5 - L.o.y, h.d * D.R(10, 95), D.R(4, 34), D.cor(["#8f938c", "#6c706c", "#b9b7ab"][i % 3]), 1 + i % 2, D.R(.3, .8))
	if livre(h.x - h.d * 3, h.y): h.x -= h.d * 3
	for z in M:
		var q: Dictionary = M[z]; var dd := absf(z.x - h.x); var f := clampf(1.25 - dd / 260, .3, 1.0); var dano := maxi(1, roundi(q.n * f * .75)); var parte: String = "cabeca" if q.cab >= 3 else "peito" if q.parte == "cabeca" else q.parte
		if q.cab >= 3 and f > .5: dano = 9
		fere(z, dano, parte, q.p, false); arremessa(z, f * minf(1, q.n / 5.0)); pausa = .13; tremor = 10
func arremessa(z: Zumbi, f: float) -> void:
	z.d = 1 if h.x > z.x else -1; z.vx = h.d * lerpf(90, 300, f); z.va = lerpf(40, 185, f); z.voa = true; z.jog = true; z.rast = 0
	if z.a == "die" and z.n in ["perna", "dobra"]: z.n = "cai"
	elif z.a == "hurt": z.a = "derr"; z.n = "cai"; z.t = 0; z.tq = 0; z.f = 0
	for i in int(26 * f): sangue(z.x + D.R(-5, 5), z.y, D.R(45, 95), h.d, 1)
## no ar ele nao raspa no chao; bateu na parede, para e escorrega
func voo(z: Zumbi, dt: float) -> void:
	var x0: float = z.x; z.x = clampf(z.x + z.vx * dt, minf(x0, 78), maxf(x0, 400))
	if absf(z.vx) > 90 and absf(z.x - x0) < absf(z.vx * dt) * .4:
		Som.toca("cai"); tremor = maxf(tremor, 6); sangue(z.x, z.y, z.alt + 60, -D.sinal(z.vx), 14); z.vx *= -.12
	if z.voa:
		z.va -= 620 * dt; z.alt += z.va * dt
		if z.alt <= 0:
			z.alt = 0; po(z.x, z.y, 9)
			if z.va < -90: z.va *= -.28; z.vx *= .7; Som.toca("cai"); tremor = maxf(tremor, 4)
			else: z.va = 0; z.voa = false
	else:
		z.vx = move_toward(z.vx, 0, 520 * dt); z.rast += absf(z.x - x0)
		if z.rast > 5: z.rast = 0; Mundo.gota(z.x * 1.5 + D.R(-10, 10), z.y * 1.5 + D.R(-3, 3), 2)

func atira() -> void:
	if h.arma: escopeta(); return
	if h.pente <= 0: Som.toca("seco"); recp = true; return
	h.pente -= 1; var L := laser(); modo("tiro"); Som.toca("tiro", 1.0, D.R(.96, 1.04)); clar = .055; fogo = L.o; tremor = 3; h.coice = 11
	var c: Array = D.CN[h.nm + 19]; h.risco = {o = L.o, p = L.p, c = Vector2(h.x * 1.5 + h.d * (c[0] + D.OX), h.y * 1.5 + c[1] + D.OY), v = .045}
	Mundo.capsula(Vector2(h.x * 1.5 + h.d * 30, L.o.y), Vector2(-h.d * D.R(28, 60), -D.R(70, 115)), h.y * 1.5 + D.R(-3, 5))
	for i in 5: grao(L.o.x, h.y * 1.5, h.y * 1.5 - L.o.y, h.d * D.R(4, 40), D.R(4, 22), D.cor("#8f938c"), 1, D.R(.2, .5))
	if L.z: fere(L.z, 9 if L.parte == "cabeca" else 1, L.parte, L.p, false)
	elif L.chao: po(L.p.x / 1.5, L.p.y / 1.5, 7)
func temBala() -> bool:
	if reserva() > 0: return true
	Som.toca("seco"); UI.dica("Sem munição. Bata com a lanterna", 2.5); return false
func luta(dt: float, vx: float, vy: float) -> bool:
	h.inv = maxf(0, h.inv - dt); h.coice = move_toward(h.coice, 0, (24 + h.coice * 9) * dt); h.tm += dt; h.anda2 = false
	if h.m == "morre":
		if h.tm > 1.3: UI.morreu(true)
		return true
	if h.m == "dano":
		var nx: float = h.x + h.vx * dt
		if livre(nx, h.y): h.x = nx
		h.vx *= exp(-11 * dt)
		if h.tm > .3: modo("")
		else: return true
	if h.m == "":
		pede = false
		if recp and not temBala(): recp = false
		if recp and carga() < cheia() and atk < 0: modo("rec"); h.r = 0; recp = false; return true
		recp = false
		if not quer() or atk >= 0 or fila: return false
		modo("saca"); Som.toca("saca")
		if not ratoOn: h.ox = h.d * 150; h.oy = altura()
		h.nm = 9
		if not ensinou: ensinou = true; UI.dica("Arraste na direita para mover o laser. A alavanca anda" if UI.toque and not mirM else "O mouse move o laser. Clique atira, R recarrega", 5)
	if h.m == "saca":
		if h.tm < .1: return true
		modo("mira")
	if h.m == "rec" and h.arma:   # um cartucho por vez; atirar interrompe
		if h.r == 0 and h.tm > .24: h.r = 1; h.pc += 1; h.rc -= 1; Som.toca("cartucho")
		if h.tm > .42:
			h.tm = 0; h.r = 0
			if h.pc >= TUBO or h.rc <= 0 or pede: Som.toca("bomba"); modo("mira" if quer() else "")
		return true
	if h.m == "rec":
		if h.r == 0: h.r = 1; Som.toca("pente")
		if h.r == 1 and h.tm > .95: h.r = 2; Som.toca("pente")
		if h.tm > 1.4: var n := mini(PENTE - h.pente, h.res); h.pente += n; h.res -= n; Som.toca("ferrolho"); modo("mira" if quer() else "")
		return true
	if ratoOn and laz == null and not (UI.toque and mirT):
		var k := 1 - exp(-22 * dt); var a := Mundo.naTela(rato); h.ox += (a.x - h.x * 1.5 - h.ox) * k; h.oy += (a.y - h.y * 1.5 - h.oy) * k
	h.ox = clampf(h.ox, 40 - h.x * 1.5, 654 - h.x * 1.5); h.oy = clampf(h.oy, -h.y * 1.5 + 4, 316 - h.y * 1.5)
	if absf(h.ox) > 12 and D.sinal(h.ox) != h.d: h.d = D.sinal(h.ox)
	if h.m == "tiro" and h.arma:
		if h.r < 0 and h.tm > .04: h.r = 0; h.coice = 30
		if h.r == 0 and h.tm > .24:
			h.r = 1; Som.toca("bomba"); var L := laser(); Mundo.capsula(Vector2(h.x * 1.5 + h.d * 24, minf(L.o.y, h.y * 1.5 - 60)), Vector2(-h.d * D.R(30, 65), -D.R(80, 120)), h.y * 1.5 + D.R(-3, 5), true)
		if h.tm > .62: h.m = "mira"
	elif h.m == "tiro" and h.tm > .2: h.m = "mira"
	if not quer() and h.m == "mira": modo(""); return false
	if recp:
		recp = false
		if carga() < cheia() and temBala(): modo("rec"); h.r = 0; return true
	var n := sqrt(vx * vx + vy * vy)
	if n and h.m == "mira":
		var F := 30.0 if vx * h.d < -.1 else 40.0; var a := vx / maxf(1, n) * F * dt; var b := vy / maxf(1, n) * F * .75 * dt; var X: float = h.x; var Y: float = h.y
		if livre(h.x + a, h.y): h.x += a
		if livre(h.x, h.y + b): h.y += b
		var dd := sqrt((h.x - X) ** 2 + ((h.y - Y) * 1.5) ** 2); var o: float = h.fm
		if dd > .01:
			h.anda2 = true; h.fm = fposmod(o + (-1 if vx * h.d < -.1 else 1) * dd / 61.39, 1)
			if ratoOn: h.ox -= (h.x - X) * 1.5
			if int(o * 2) != int(h.fm * 2): Som.passo()
	if pede and h.m == "mira": pede = false; atira()
	return true

# ---------- zumbis
func anda3(z: Zumbi, dx: float, dy: float) -> bool:
	var ok := false
	if z.ent or livre(z.x + dx, z.y, true): z.x += dx; ok = true
	if livre(z.x, z.y + dy, true): z.y += dy
	elif absf(dx) < .05: ok = false
	return ok
func caindo(z: Zumbi, dt: float) -> bool:
	var Q: Array = CAI[z.n]; var N := Q.size(); z.tq += dt; var t := z.tq; var i := 0
	while i < N and t > Q[i]: t -= Q[i]; i += 1
	if i >= N - 3 and z.f < N - 3: Som.toca("cai"); po(z.x, z.y, 9); tremor = maxf(tremor, 2)
	z.f = i; var x := clampf(z.x, 94, 384)
	if not z.ent and x != z.x: z.x = move_toward(z.x, x, 110 * dt)
	return i >= N
func zumbi(z: Zumbi, dt: float) -> void:
	z.t += dt; z.fl = maxf(0, z.fl - dt); var dx: float = h.x - z.x; var dy: float = h.y - z.y; var dd := absf(dx)
	if z.fer and z.a != "die":
		z.gt -= dt
		if z.gt < 0: z.gt = D.R(.25, .7) / z.fer; grao(z.x * 1.5 + D.R(-6, 6), z.y * 1.5, D.R(40, 70), 0, 0, D.cor(CORJ[1]), 1, 2, true, true)
	if z.jog and z.a in ["die", "derr"]: voo(z, dt)
	if z.a == "die":
		if caindo(z, dt) and not z.poca and not z.voa and absf(z.vx) < 20: z.poca = true; Mundo.poca(z.x * 1.5 + z.d * (1 if z.n == "perna" or z.n == "dobra" else -1) * (44 if z.n == "cabeca" else 22), z.y * 1.5, D.R(20, 28))
		if not z.jog: z.vx = move_toward(z.vx, 0, (300 if z.n == "cabeca" else 240) * dt)
		if not z.jog: anda3(z, z.vx * dt, 0)
		return
	z.ger -= dt
	if z.ger < 0: z.ger = D.R(3, 8); Som.gemido(clampf(.32 - dd / 1300, .04, .3))
	match z.a:
		"derr":
			caindo(z, dt)
			if z.t > 2.1 and not z.voa: z.jog = false; z.vx = 0; z.a = "ergue"; z.t = 0; Som.gemido(.35)
			return
		"ergue":
			z.f = maxi(0, 13 - int(z.t * 14))
			if z.t > 1: z.a = "idle"; z.t = 0; z.f = 0; z.cd = maxf(z.cd, .3)
			return
		"hurt":
			z.vx = move_toward(z.vx, 0, 340 * dt); anda3(z, z.vx * dt, 0); z.f = 1 + int(z.t / DOR[z.n])
			if z.f >= D.ZN[z.n][1]: z.a = "idle"; z.t = 0; z.f = 0; z.cd = maxf(z.cd, .25)
			return
		"atk":
			if z.t > ZQT[z.f]:
				z.t -= ZQT[z.f]; z.f += 1
				if z.f == 3: z.vx = z.d * 120
				if z.f > 4: z.a = "idle"; z.t = 0; z.f = 0; z.cd = D.R(.8, 1.5); z.vx = 0; return
			z.vx = move_toward(z.vx, 0, 300 * dt)
			if not (z.vx * z.d > 0 and dx * z.d < 17): anda3(z, z.vx * dt, 0)
			if z.f == 3 and not z.hit and dx * z.d > -8 and dx * z.d < 38 and absf(dy) < 12 and h.inv <= 0 and h.m != "morre" and not (atk >= 2 and atk < 9.5):
				z.hit = true; h.hp -= 1; h.inv = 1.1; h.d = -z.d; Som.toca("dano"); tremor = 6; pausa = .08; sangue(h.x, h.y, 86, z.d, 22 if h.hp <= 0 else 12); modo("morre" if h.hp <= 0 else "dano"); h.vx = z.d * 130; pede = false; fila = false
				if h.hp <= 0: mirT = false
			return
	if h.m == "morre": z.a = "idle"; z.f = int(z.t * 4) % 8; return
	z.cd -= dt
	if dd > 4 and not z.ent: z.d = 1 if dx > 0 else -1
	if not z.ent and dd < 31 and absf(dy) < 8 and z.cd <= 0 and zs.filter(func(q): return q.a == "atk").size() < 2: z.a = "atk"; z.t = 0; z.f = 0; z.hit = false; Som.gemido(.3); return
	var tx := dx - D.sinal(dx) * (48 if z.cd > .25 and dd < 70 else 26); var ty := dy
	for q in zs:
		if q == z or q.a == "die": continue
		var ex: float = z.x - q.x; var ey: float = (z.y - q.y) * 2; var r := sqrt(ex * ex + ey * ey)
		if r < 30 and r > 0: tx += ex / r * 30; ty += ey / r * 14
	if z.ent:
		tx = -60 * z.ent; ty = 0; z.d = -z.ent
		if (z.x < 418) if z.ent > 0 else (z.x > 59): z.ent = 0
	if z.desv > 0: z.desv -= dt; ty = z.dl * 40; tx *= .3
	var r := sqrt(tx * tx + ty * ty * 1.69)
	if r > 5:
		z.vx = move_toward(z.vx, tx / r * z.vel, 160 * dt); z.vy = move_toward(z.vy, ty / r * z.vel * .75, 160 * dt); var X := z.x; var Y := z.y; var ok := anda3(z, z.vx * dt, z.vy * dt)
		z.fase = fposmod(z.fase + (-1 if z.vx * z.d < -3 else 1) * sqrt((z.x - X) ** 2 + (z.y - Y) ** 2) / 44.51, 1); z.a = "walk"; z.f = int(z.fase * 24)
		if not ok and not z.desv > 0 and absf(tx) > 8: z.desv = .8; z.dl = 1 if z.y > 150 else -1
	else:
		z.vx = 0; z.vy = 0
		if z.a != "idle": z.a = "idle"; z.t = 0
		z.f = int(z.t * 4) % 8

func quadro(dt: float) -> void:
	clar = maxf(0, clar - dt); tremor = maxf(0, tremor - dt * 16)
	if h.risco != null:
		h.risco.v -= dt
		if h.risco.v <= 0: h.risco = null
	if pausa > 0: pausa -= dt; return
	passo(dt); Hist.saidas(); Hist.procura()
	for z in zs.duplicate(): zumbi(z, dt)
	if h.m == "dano" or h.m == "morre": Hist.larga()
	if h.m != "morre":
		for z in zs:
			if z.a in ["die", "derr", "ergue"] or z.ent: continue
			var dx: float = h.x - z.x
			if absf(dx) < 15 and absf(h.y - z.y) < 7:
				var n: float = z.x + (-15 if dx < 0 else 15)
				if livre(n, h.y): h.x += clampf(n - h.x, -260 * dt, 260 * dt)
	var i := part.size()
	while i > 0:
		i -= 1; var p: Grao = part[i]; p.v -= dt; p.x += p.vx * dt; p.z += p.vz * dt
		if p.g:
			if p.z <= 0:
				if p.sg: Mundo.gota(p.x, p.y, p.s); p.v = 0
				p.z = 0; p.vx = 0; p.vz = 0
			else: p.vz -= (520 if p.sg else 330) * dt
		else: p.vx *= exp(-3 * dt)
		if p.v <= 0: part.remove_at(i)
func pose() -> int:
	var M := D.MV
	if h.arma:
		match h.m:
			"saca": return M.esaca.i + clampi(int(h.tm / .034), 0, 2)
			"mira": return M.emira.i + h.nm
			"tiro": return (M.etiro.i if h.tm > .04 and h.tm < .16 else M.ebomba.i if h.tm > .24 and h.tm < .44 else M.emira.i) + h.nm
			"rec": return M.erec.i + int(h.tm / .42 * 4) % 4
	match h.m:
		"saca": return M.saca.i + clampi(int(h.tm / .034), 0, M.saca.n - 1)
		"mira": return M.mira.i + h.nm
		"tiro": return (M.mira.i if h.tm >= .1 else M.tiro.i) + h.nm
		"rec": return M.rec.i + clampi(int(h.tm / .18), 0, M.rec.n - 1)
		"dano": return M.dano.i + clampi(int(h.tm / .05), 0, M.dano.n - 1)
		"morre": return M.morre.i + clampi(int(h.tm / .048), 0, M.morre.n - 1)
	if atk >= 0: return M.atk.i + mini(17, int(atk))
	if h.st == "arr": return umaVez(M["arrr" if h.a else "arrw"])
	if h.st == "fre": return umaVez(M[("frer" if h.a else "frew") + str(h.k)])
	if h.st == "cic": var c: Dictionary = M.walk if h.g < .17 else M.run if h.g > .83 else M.mix0 if h.g < .5 else M.mix1; return c.i + int(h.f * c.n) % c.n
	return int(h.tp * 2.6) % 8
func umaVez(m: Dictionary) -> int: return m.i + clampi(roundi(h.u * (m.n + 1)) - 1, 0, m.n - 1)
