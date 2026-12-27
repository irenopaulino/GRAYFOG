extends Joguinho
## Abertura. Forca: a batida que racha e o golpe que vira. Precisao: o fogo e aparar o ovo
const FALAS := {ini = ["RÁDIO", "Duas e dez da manhã na Rádio Grayfog. Chove há dezenove dias."], fogo = ["FISCHER", "Na Califórnia eu prendia assassino. Aqui eu multo pescador."], racha = ["RÁDIO", "O Lago Negro segue fechado. É o terceiro afogamento do ano."], frita = ["FISCHER", "Três investigadores antes de mim. Um infartou, um se matou, um sumiu."], frita2 = ["FISCHER", "E eu aceitei o emprego."], vira = ["FISCHER", "Ainda tenho mão boa pra alguma coisa."], suja = ["FISCHER", "Esse era o bonito."]}
const HB := Vector2(112, 68); const RF := 42.0; const NB := Vector2(212, 134); const PR := Vector2(29, 56); const EG := Vector2(208, 26)
var novo := true; var rest := 3; var dito := {}; var fila := []; var filaT := 0.0; var fg := {}
var p := Vector2.ZERO; var alv := Vector2.ZERO; var fogo := 0.0; var f0 := 0.0; var aceso := false; var isq := 0.0; var fa := 0.0; var seg := ""; var pt := []; var par := 0.0; var chi := 0.0; var trem := 0.0
var st := 1; var o := EG; var racha := 0.0; var c := [0.0, 0.0]; var q := [0.0, 0.0]; var lado := 0; var gema := true; var casca := false; var gruda := 0.0; var e := Vector2.ZERO; var ar = null; var virou := false; var dob := false; var dv := 0.0; var volta := false
var H_ := []; var vp := 0.0; var vx := 0.0; var vt := 0.0; var g0 := Vector2.ZERO; var tm := 0.0; var btT := 0.0; var sujo := []
func _init() -> void: w = 240; h = 160; esc = 3
func ini() -> void:
	if novo: novo = false; rest = 3; sujo = []
	p = Vector2.ZERO; alv = Vector2.ZERO; fogo = 0; aceso = false; isq = 0; seg = ""; pt = []; par = 0; chi = 0; trem = 0; bota(); diz("ini")
func bota() -> void: st = 1; o = EG; racha = 0; c = [0.0, 0.0]; q = [0.0, 0.0]; lado = 0; gema = true; casca = false; gruda = 0; e = Vector2.ZERO; ar = null; virou = false; dob = false; dv = 0; volta = false; vp = 0
func diz(k: String) -> void:
	if not dito.has(k): dito[k] = 1; fila.append(FALAS[k])
func legenda(dt: float) -> void:
	filaT -= dt
	if filaT > 0: return
	if fila.is_empty():
		if filaT < -1: UI.legenda("", "")
		return
	var a: Array = fila.pop_front(); UI.legenda(a[0], a[1]); filaT = 2.2 + a[1].length() * .045
func cen() -> Vector2: return HB + p
func baixa(x: float, y: float) -> void:
	if fim: return
	par = 0; var P := Vector2(x, y); var a := cen(); tm = D.agora()
	if P.distance_to(NB) < 22: seg = "fogo"; f0 = fogo; isq = 0; return
	if st < 3 and P.distance_to(o) < 20: seg = "ovo"; volta = false; Som.toca("papel", .5); return
	var k := clampf((x - a.x) * .65 + (y - a.y) * .76, 0, 90)
	if P.distance_to(a) < RF + 3 or P.distance_to(a + Vector2(k * .65, k * .76)) < 13: seg = "pan"; H_ = [[D.agora(), x, y]]; vp = 0; g0 = P - p
func move(x: float, y: float, dx: float, dy: float) -> void:
	par = 0; var n := D.agora(); var dt := maxf(.008, (n - tm) / 1000); tm = n
	if seg == "fogo": fogo = clampf(f0 + (x - Pz.PD.o.x - y + Pz.PD.o.y) / 62, 0, 1); return
	if seg == "pan":
		alv = Vector2(clampf(x - g0.x, -88, 26), clampf(y - g0.y, -44, 26)); H_ = H_.filter(func(a): return n - a[0] < 70); H_.append([n, x, y]); var h0: Array = H_[0]; var T: float = (n - h0[0]) / 1000
		if T > .025:
			var v: float = (h0[2] - y) / T
			if v > vp: vp = v; vx = (x - h0[1]) / T
		vt = n; return
	if seg != "ovo": return
	if dt <= .09: dv = dv * .4 + .6 * H2(dx, dy) / dt
	var v := dv; var a := cen(); var d0 := o.distance_to(a); o = Vector2(x, y); var d1 := o.distance_to(a)
	if st == 1 and (d0 - RF) * (d1 - RF) <= 0 and d0 != d1 and n - btT > 120:
		btT = n
		if v > 780: explode(o); return
		racha += .12 if v < 60 else v / 430; trem = minf(4, 1 + v / 120); Som.bateOvo(v)
		if racha >= 1: st = 2; casca = racha > 1.75; Som.toca("racha"); diz("racha")
func gr(x: float, y: float, a: float, b: float, v: float, k: String, s: int, f := false) -> void: pt.append({x = x, y = y, a = a, b = b, v = v, c = k, s = s, f = f})
func explode(P: Vector2) -> void:
	Som.toca("racha"); Som.toca("plof"); trem = 5
	for i in 26: gr(P.x, P.y, D.R(-60, 60), D.R(-70, 20), D.R(.4, .9), ["#e9e2cc", "#e0a02c", "#cfd4c4"][i % 3], 1 + i % 2)
	perde(P)
func perde(P: Vector2) -> void:
	diz("suja"); seg = ""; sujo.append(P); rest -= 1
	if rest <= 0: st = 5; termina("Três ovos no chão. Fica o uísque, que esse eu não derrubo.")
	else: bota()
func solta(_x: float, _y: float, _t: bool) -> void:
	var s := seg; seg = ""
	if s == "fogo":
		if not aceso: fogo = 0; Som.toca("clac")
		elif fogo < .05: aceso = false; fogo = 0; Som.toca("clac")
		return
	if s == "pan": alv = Vector2.ZERO; return
	if s != "ovo": return
	var d := o.distance_to(cen())
	if st == 2 and d < RF - 6:
		st = 3; e = (o - cen()) * .6
		if casca: gema = false
		Som.toca("plof")
		if aceso: Som.fritura(.5)
		diz("frita")
	elif st == 2 and o.distance_to(EG) > 30 and d > RF + 4: Som.toca("plof"); perde(o)
	else: volta = true
func termina(t: String) -> void:
	if fim: return
	fim = .01; acaba(2.6, func(): fila = []; UI.legenda("", ""); Hist.fecha(); Hist.fala("Fischer", t); Hist.abDepois = true)
func serve() -> void:
	st = 4; Som.toca("prato"); var m: float = maxf(q[0], q[1]); e = Vector2.ZERO
	termina("Rasgou a gema. No estômago fica tudo igual." if not gema else "Queimado. Combina com a minha carreira." if m > .55 else "Cru. Já comi coisa pior em plantão." if c[0] < .6 else "Virado no ar, sem estourar a gema. Pena que ninguém viu." if virou and c[1] > .25 else "Gema mole, borda firme. A melhor coisa que fiz este mês.")
func passo(dt: float) -> void:
	legenda(dt); par += dt; trem = maxf(0, trem - dt * 14); dt = maxf(dt, .001)
	if fim: fim += dt
	if volta and st < 3:
		o += (EG - o) * minf(1, dt * 9)
		if seg != "" or o.distance_to(EG) < .6: volta = false
	if seg == "fogo" and not aceso and fogo > .1:
		isq += dt
		if int(isq * 7) != int((isq - dt) * 7): Som.toca("isqueiro"); fa = .05
		if isq > .62: aceso = true; Som.toca("acendeFogo"); diz("fogo")
	fa = maxf(0, fa - dt); var o_ := p; p += (alv - p) * (1 - exp(-(26 if seg == "pan" else 7) * dt)); var dp := p - o_
	for i in range(pt.size() - 1, -1, -1):
		var a: Dictionary = pt[i]; a.v -= dt
		if a.v < 0: pt.remove_at(i); continue
		a.x += a.a * dt; a.y += a.b * dt
		if not a.f: a.b += 150 * dt
	if st != 3: return
	var F := fogo if aceso else 0.0; var l := lado; var a := cen()
	if ar != null:
		var d := dt * .75; ar.t += d; ar.z += ar.vz * d; ar.vz -= 420 * d; ar.r += d * .72; ar.x += ar.vx * d; ar.y += (HB.y - ar.y) * 1.6 * d
		if ar.z <= 0 and ar.vz < 0:
			var A: Dictionary = ar; ar = null; var v := Vector2(A.x, A.y) - a
			if v.length() > RF - 5:
				Som.toca("plof")
				for i in 14: gr(A.x, A.y, D.R(-40, 40), D.R(-40, 5), .6, "#e9e2cc" if i % 3 else "#e0a02c", 2)
				return perde(Vector2(A.x, A.y))
			e = v * .6; gruda = 0; var r := fmod(A.r, 1); Som.toca("plof"); Som.fritura(.6); trem = 3
			if r > .32 and r < .7: lado ^= 1; virou = true; diz("vira")
			elif r > .12 and r < .88: gema = false; dob = true
		return
	var lon := .25 if p.length() > 30 else 1.0; c[l] += dt * (.03 + F * .17 if F > 0 else 0.0) * lon; q[l] += dt * lon * (maxf(0, F - .62) * .42 + (F * .3 if c[l] > 1.05 else 0.0)); gruda = minf(1, gruda + dt * F * .16)
	if c[0] > .45: diz("frita2")
	chi -= dt
	if chi < 0 and F > 0: chi = .09; Som.fritura(F * lon * (1.1 - .5 * minf(1, c[l])))
	if F > .1 and randf() < dt * F * 9: gr(a.x + D.R(-26, 26), a.y + D.R(-20, 20), D.R(-14, 14), D.R(-46, -18), D.R(.15, .4), "#e8d79a", 1)
	if q[l] > .2 and randf() < dt * 22 * minf(1, q[l]): gr(a.x + e.x + D.R(-12, 12), a.y + e.y, D.R(-5, 5), D.R(-26, -14), D.R(.7, 1.3), "#4a4a4c" if q[l] > .6 else "#85888a", 2, true)
	var m := dp.length()
	if m > .15:
		gruda = maxf(0, gruda - m * .022); var s := 0.0 if gruda > .6 else .5; e -= dp * s
		if s and m > 1: Som.raspa()
	e = e.limit_length(RF - 24)
	# o ovo sai no auge do golpe, com a forca do golpe
	var fo := vp; var ag := D.agora(); var sai := fo > 150 and (p.y < -15 or ag - vt > 60)
	if fo and ag - vt > 140: vp = 0
	if sai and c[l] > .42:
		vp = 0; H_ = []
		if gruda > .6: gema = false; gruda = .2; Som.toca("trava"); trem = 3
		ar = {x = a.x + e.x, y = a.y + e.y, z = 1.0, vz = clampf(60 + fo * .2, 60, 270), vx = clampf(vx * .12, -38, 38), r = 0.0, t = 0.0}; Som.toca("joga"); return
	if H2(a.x - PR.x - 14, a.y - PR.y) < 22 and c[0] > .12:
		if gruda > .6: gema = false
		serve()
func ovoF(x: float, y: float, s: float) -> void:
	var l := lado; var k: float = c[l]; var u: float = q[l]; var k2: float = c[l ^ 1]; var u2: float = q[l ^ 1]
	var cima := mis([240, 234, 214], [120, 72, 34], maxf(0, (u2 - .05) * 1.3) + (.12 if k2 > .9 else 0.0)) if virou else mis([206, 214, 196], [244, 240, 226], k * 1.5); var bor := mis([222, 220, 198], [96, 52, 22], maxf(0, k - .55) * .9 + u * 1.2); var W := 13 if dob else 19
	for B in [[14, 0, bor], [12, 2, cima]]:
		var n: int = B[0]
		for j in range(-n, n + 1): var hh: float = sqrt(1 - (j / (n + .5)) ** 2) * (W - B[1]); var L := hh * (1 + .14 * sin(j * .55 + 1)); var R := hh * (1 + .12 * sin(j * .42 + 4)); g.draw_rect(Rect2(roundf(x - L), roundf(y + j * s), roundf(L + R) + 1, 1), B[2])
	if k < .5 and not virou: al = .35; elip("#8f9a8c", x + 5, y + 5 * s, 6, 3 * s); al = 1
	if virou: elip(mis([232, 208, 140], [120, 72, 34], u2), x - 1, y, 6, 5 * s); return
	if gema: elip("#b8761a", x - 1, y + 1, 7, 6 * s); elip(mis([240, 170, 44], [214, 150, 70], k - .8), x - 1, y, 6, 5.4 * s); ret("#ffe08a", x - 4, y - 3 * s, 3, 1); ret("#ffe08a", x - 4, y - 2 * s, 1, 1)
	else: elip("#d99224", x + 1, y + 1, 10, 6 * s); elip("#eeb040", x - 2, y, 6, 4 * s)
func ovoI(x: float, y: float, k: float, ab: bool) -> void:
	x = roundf(x); y = roundf(y); elip("#8d7a63", x + 1, y + 1, 7, 9); elip("#dcc6a6", x, y, 7, 9); elip("#efe0c6", x - 2, y - 3, 3, 3)
	if k > .05: reta("#5a4633", x - 6, y + 1, x - 2, y - 1)
	if k > .35: reta("#5a4633", x - 2, y - 1, x + 2, y + 2)
	if k > .7: reta("#5a4633", x + 2, y + 2, x + 7, y)
	if ab: ret("#2b2118", x - 6, y, 13, 2); ret("#e0a02c", x - 3, y + 1, 6, 1)
func fogaoF(T: Traco) -> void:
	T.ret("#1b1e20", 0, 0, 240, 160)
	for i in 9: T.ret("#212527", 0, i * 20, 240, 1)
	T.ret("#2c3134", 52, 6, 144, 148); T.ret("#3b4245", 52, 6, 144, 2); T.ret("#15181a", 52, 152, 144, 2); T.elip("#17191b", HB.x, HB.y, 50, 46); T.elip("#0e0f10", HB.x, HB.y, 34, 31)
	for i in 4: var n := i * TAU / 4 + .78; T.reta("#0a0b0c", HB.x + cos(n) * 18, HB.y + sin(n) * 16, HB.x + cos(n) * 50, HB.y + sin(n) * 46, 3)
	T.elip("#0d0e0f", PR.x + 2, PR.y + 3, 26, 24); T.elip("#b9b6a8", PR.x, PR.y, 26, 24); T.elip("#d9d6c6", PR.x, PR.y - 1, 24, 22); T.elip("#c5c2b2", PR.x, PR.y, 17, 15); T.elip("#d2cfbf", PR.x, PR.y, 16, 14); T.ret("#0f1112", 199, 8, 38, 40); T.ret("#6d675a", 197, 6, 38, 40); T.ret("#837c6c", 197, 6, 38, 2)
func panF(T: Traco) -> void:
	const X := .65; const Y := .76; const a := 46; const b := 44
	T.reta("#0c0d0e", a + X * 40 + 2, b + Y * 40 + 3, a + X * 88 + 2, b + Y * 88 + 3, 9); T.reta("#23211f", a + X * 40, b + Y * 40, a + X * 88, b + Y * 88, 8); T.reta("#3a3632", a + X * 44 - 2, b + Y * 44 - 1, a + X * 86 - 2, b + Y * 86 - 1, 2)
	T.elip("#0c0d0e", a + 2, b + 4, 42, 39); T.elip("#4a4e51", a, b, 42, 39); T.elip("#2a2c2e", a, b, 40, 37); T.elip("#17181a", a, b, 37, 34); T.elip("#1f2123", a - 2, b - 2, 32, 29); T.elip("#292c2e", a - 13, b - 15, 10, 4)
func des(t: float) -> void:
	var tx := roundf(sin(t * 90) * trem * .5); var a := cen().round() + Vector2(tx, 0); var F := fogo if aceso else 0.0; g.draw_texture(fig(fg, "f", 240, 160, fogaoF), Vector2.ZERO)
	if F > 0:
		al = .10 + .12 * F; elip("#4a86c8", HB.x, HB.y, 50 + F * 8, 46 + F * 8); al = 1
		for i in 30: var n := i * TAU / 30; var L := 3 + F * 11 + sin(t * 19 + i * 2.4) * (1 + F * 1.6); var k := cos(n); var u := sin(n) * .93; reta("#e08a34" if F > .68 and i % 3 == 0 else "#3d78c4", HB.x + k * 37, HB.y + u * 37, HB.x + k * (37 + L), HB.y + u * (37 + L), 2); ret("#a9d4f2", HB.x + k * (37 + L * .55), HB.y + u * (37 + L * .55), 1, 1)
	elif fa > 0:
		for i in 6: ret("#cfe6ff", HB.x + D.R(-8, 8) + 30, HB.y + D.R(-8, 8) + 20, 2, 2)
	for i in 4:
		var X := 207 + i % 2 * 18; var Y := 16 + (i >> 1) * 19; elip("#4b463c", X, Y, 7, 7)
		if i and i < rest: ovoI(X, Y, 0, false)
	for s in sujo: elip("#c9cbb8", s.x, s.y, 12, 7); elip("#d99224", s.x + 2, s.y, 5, 3)
	if st == 4: ovoF(PR.x, PR.y, .9)
	g.draw_texture(fig(fg, "p", 130, 130, panF), a - Vector2(46, 44))
	if F > .62: al = (F - .62) * .7; elip("#8a3a1c", a.x, a.y, 34, 31); al = 1
	if st == 3:
		if ar != null:
			var s := maxf(.12, absf(cos(ar.r * TAU))); al = .4; elip("#000000", ar.x, ar.y, 15, 9); al = 1; var l := lado; var v := virou
			if ar.r > .25 and ar.r < .75 and not v: virou = true; lado = 1
			ovoF(ar.x, ar.y - ar.z, s); virou = v; lado = l
		else: ovoF(a.x + e.x, a.y + e.y, .92)
	if st < 3: ovoI(o.x + (tx if seg == "ovo" else 0.0), o.y, racha, st == 2)
	for s in pt: al = minf(.55, s.v) if s.f else 1.0; ret(s.c, s.x, s.y, s.s, s.s)
	al = 1; var an := -2.2 + fogo * 3.6; elip("#0c0d0e", NB.x + 1, NB.y + 2, 17, 17); elip("#4c5356", NB.x, NB.y, 16, 16); elip("#202427", NB.x, NB.y, 14, 14); reta("#d8c79a", NB.x + cos(an) * 3, NB.y + sin(an) * 3, NB.x + cos(an) * 12, NB.y + sin(an) * 12, 3)
	for i in 9: var u := -2.2 + i * .45; ret(("#d0602f" if i > 5 else "#5a9be0") if i / 8.0 <= fogo and fogo > 0 else "#50585b", NB.x + cos(u) * 20, NB.y + sin(u) * 20, 2, 2)
	# ajuda so quando a pessoa para
	if par > 1.6 and not fim and seg == "":
		var u := fmod(par - 1.6, 2.2) / 2.2; var on := u > .15 and u < .75; var k := (u - .2) * 2.6
		if not aceso: mao(NB.x + passa((u - .2) * 2.2, 0, 16), NB.y - passa((u - .2) * 2.2, 0, 14), on)
		elif st == 1: mao(passa(k, EG.x, a.x + RF), passa(k, EG.y, a.y - 10), on)
		elif st == 2: mao(passa(k, o.x, a.x), passa(k, o.y, a.y), on)
		elif st == 3 and c[lado] > .6:
			if not virou and q[0] < .3: mao(a.x + 38, a.y + 48 - passa((u - .35) * 7, 0, 34), on)
			else: mao(a.x - passa((u - .2) * 2.2, 0, 66), a.y, on)
