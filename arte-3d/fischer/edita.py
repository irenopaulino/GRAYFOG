import re
def ed(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:70]);s=s.replace(a,b)
    open(f,'w').write(s)
ed('luta.gd',[
("const PENTE := 8\n","const PENTE := 8\nconst TUBO := 5       # cartuchos dentro da escopeta\nconst CHUMBO := 9     # chumbos por tiro\n"),
("var nm := 9; var coice := 0.0\n","var nm := 9; var coice := 0.0; var arma := 0; var pc := 0; var rc := 0   # arma: 0 pistola, 1 escopeta\n"),
("var ult := -1\n","var ult := -1; var alt := 0.0; var va := 0.0; var voa := false; var rast := 0.0   # alt: altura do voo quando a escopeta joga longe\n"),
("func quer() -> bool:","""func cheia() -> int: return TUBO if h.arma else PENTE
func carga() -> int: return h.pc if h.arma else h.pente
func reserva() -> int: return h.rc if h.arma else h.res
func troca(a: int) -> void:
	if a == h.arma or a == 1 and not Hist.tem("esc"): return
	h.arma = a; h.coice = 0; Som.toca("bomba" if a else "saca")
	if h.m in ["mira", "tiro", "rec", "saca"]: modo("saca")
func quer() -> bool:"""),
("D.CN[n + kk]; return","D.CN[n + kk + (38 if h.arma else 0)]; return"),
("""var piso := minf(maxf(Y + 10, alvo.y + 4), 316)
	var V :=""","""var piso := minf(maxf(Y + 10, alvo.y + 4), 316)
	return raio(o, u, piso)
func raio(o: Vector2, u: Vector2, piso: float, fora := []) -> Dictionary:
	var V :="""),
('zs.filter(func(z): return z.a != "die"); V.sort','zs.filter(func(z): return z.a != "die" and not z in fora); V.sort'),
("""func atira() -> void:
""","""## escopeta: nove chumbos em leque. Quem leva de perto sai voando; metade dos chumbos atravessa e pega quem vem atras
func escopeta() -> void:
	if h.pc <= 0: Som.toca("seco"); recp = true; return
	h.pc -= 1; var L := laser(); modo("tiro"); h.r = 0; Som.toca("escopeta", 1.0, D.R(.96, 1.04)); clar = .1; fogo = L.o; tremor = 9; h.coice = 30; pausa = .05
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
	h.risco = {o = L.o, p = L.p, c = Vector2(h.x * 1.5 + h.d * (c[0] + D.OX), h.y * 1.5 + c[1] + D.OY), v = .06, fios = fios}
	for i in 16: grao(L.o.x + h.d * D.R(0, 14), h.y * 1.5, h.y * 1.5 - L.o.y, h.d * D.R(10, 95), D.R(4, 34), D.cor(["#8f938c", "#6c706c", "#b9b7ab"][i % 3]), 1 + i % 2, D.R(.3, .8))
	if livre(h.x - h.d * 3, h.y): h.x -= h.d * 3
	for z in M:
		var q: Dictionary = M[z]; var dd := absf(z.x - h.x); var f := clampf(1.25 - dd / 260, .3, 1.0); var dano := maxi(1, roundi(q.n * f * .75)); var parte: String = "cabeca" if q.cab >= 3 else "peito" if q.parte == "cabeca" else q.parte
		if q.cab >= 3 and f > .5: dano = 9
		fere(z, dano, parte, q.p, false); arremessa(z, f * minf(1, q.n / 5.0)); pausa = .13; tremor = 10
func arremessa(z: Zumbi, f: float) -> void:
	z.d = 1 if h.x > z.x else -1; z.vx = h.d * lerpf(110, 390, f); z.va = lerpf(40, 175, f); z.voa = true; z.rast = 0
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
"""),
("	if h.res > 0: return true","	if reserva() > 0: return true"),
("		if recp and h.pente < PENTE and atk < 0:","		if recp and carga() < cheia() and atk < 0:"),
("		if h.pente < PENTE and temBala(): modo","		if carga() < cheia() and temBala(): modo"),
("""	if h.m == "rec":
""","""	if h.m == "rec" and h.arma:   # um cartucho por vez; atirar interrompe
		if h.r == 0 and h.tm > .24: h.r = 1; h.pc += 1; h.rc -= 1; Som.toca("cartucho")
		if h.tm > .42:
			h.tm = 0; h.r = 0
			if h.pc >= TUBO or h.rc <= 0 or pede: Som.toca("bomba"); modo("mira" if quer() else "")
		return true
	if h.m == "rec":
"""),
("""	if h.m == "tiro" and h.tm > .2: h.m = "mira"
""","""	if h.m == "tiro" and h.arma:
		if h.r == 0 and h.tm > .24:
			h.r = 1; Som.toca("bomba"); var L := laser(); Mundo.capsula(Vector2(h.x * 1.5 + h.d * 24, minf(L.o.y, h.y * 1.5 - 60)), Vector2(-h.d * D.R(30, 65), -D.R(80, 120)), h.y * 1.5 + D.R(-3, 5), true)
		if h.tm > .62: h.m = "mira"
	elif h.m == "tiro" and h.tm > .2: h.m = "mira"
"""),
("""	if z.a == "die":
		if caindo(z, dt) and not z.poca:""","""	if (z.voa or z.vx) and z.a in ["die", "derr"] and h.arma: voo(z, dt)
	if z.a == "die":
		if caindo(z, dt) and not z.poca and not z.voa and absf(z.vx) < 20:"""),
("""* dt); anda3(z, z.vx * dt, 0); return
	z.ger""","""* dt)
		if not h.arma: anda3(z, z.vx * dt, 0)
		return
	z.ger"""),
("""func pose() -> int:
	var M := D.MV
""","""func pose() -> int:
	var M := D.MV
	if h.arma:
		match h.m:
			"saca": return M.esaca.i + clampi(int(h.tm / .034), 0, 2)
			"mira": return M.emira.i + h.nm
			"tiro": return (M.etiro.i if h.tm < .14 else M.ebomba.i if h.tm > .24 and h.tm < .44 else M.emira.i) + h.nm
			"rec": return M.erec.i + int(h.tm / .42 * 4) % 4
"""),
])
# a troca de arma no meio do voo nao pode travar o zumbi: usa a marca do proprio zumbi
s=open('luta.gd').read()
s=s.replace('if (z.voa or z.vx) and z.a in ["die", "derr"] and h.arma: voo(z, dt)','if z.jog and z.a in ["die", "derr"]: voo(z, dt)').replace("		if not h.arma: anda3(z, z.vx * dt, 0)\n","		if not z.jog: anda3(z, z.vx * dt, 0)\n").replace("var voa := false; var rast","var voa := false; var jog := false; var rast").replace("z.voa = true; z.rast = 0","z.voa = true; z.jog = true; z.rast = 0")
s=s.replace("""		z.vx = move_toward(z.vx, 0, (300 if z.n == "cabeca" else 240) * dt)
""","""		if not z.jog: z.vx = move_toward(z.vx, 0, (300 if z.n == "cabeca" else 240) * dt)
""").replace('if z.t > 2.1: z.a = "ergue"','if z.t > 2.1 and not z.voa: z.jog = false; z.vx = 0; z.a = "ergue"')
open('luta.gd','w').write(s)
ed('mundo.gd',[
("func capsula(p: Vector2, v: Vector2, piso: float) -> void:","func capsula(p: Vector2, v: Vector2, piso: float, cart := false) -> void:"),
("piso = piso, t = 0.0})","piso = piso, t = 0.0, cart = cart})"),
("clarao.energy = 1.0","clarao.energy = 1.7 if Luta.h.arma else 1.0"),
('D.cor("#b88a3e")); g.draw_rect(Rect2(P - (Vector2(2, 1)','D.cor("#8c2620" if c.cart else "#b88a3e")); g.draw_rect(Rect2(P - (Vector2(2, 1)'),
("		fio(g, A.o, A.p, 14, Color(1, .886, .627, .8))\n","""		if A.has("fios"):
			for p in A.fios: fio(g, A.o, p, 10, Color(1, .886, .627, .55))
			if Luta.clar > 0:   # labareda da escopeta
				var o: Vector2 = A.c; var e: Vector2 = (A.p - A.o).normalized(); var lado := e.orthogonal()
				for q in [[30.0, 9.0, "#c8541e"], [22.0, 7.0, "#ffb347"], [13.0, 4.0, "#fff3c4"]]:
					for a in int(q[0]): var w: float = q[1] * sin(PI * minf(1, (a + 3) / q[0])) * (1.0 if a % 3 else .7); g.draw_rect(Rect2((o + e * a - lado * w).round(), Vector2.ONE * 2), D.cor(q[2])); for b in int(w * 2): g.draw_rect(Rect2((o + e * a + lado * (b - w)).round(), Vector2.ONE * 2), D.cor(q[2]))
		else: fio(g, A.o, A.p, 14, Color(1, .886, .627, .8))
"""),
("for z in Luta.zs: acende(z.B, z.S, Luta.qz(z), z.x, z.y, z.d, -1, z.fl > 0, z.ent); ordem","for z in Luta.zs: acende(z.B, z.S, Luta.qz(z), z.x, z.y, z.d, -1, z.fl > 0, z.ent); z.B.position.y -= roundf(z.alt * 1.5); ordem"),
])
ed('historia.gd',[
('return "%d balas de pistola." % q\n','return "%d balas de pistola." % q\nfunc cart(q: int) -> String: Luta.h.rc += q; return "%d cartuchos de escopeta." % q\nfunc ganhaEsc() -> void: acha("esc"); Luta.h.pc = Luta.TUBO; Luta.h.rc += 10\n'),
('''"Só cabides." if tem("roupa") else "Dentro de uma caixa de sapato, " + balas("roupa", 8)''','''"Só cabides." if tem("roupa") else pegaRoupa()'''),
('"Atrás das conservas, " + balas("pote", 6)','"Atrás das conservas, " + balas("pote", 6) + " E mais " + cart(4)'),
('"Atrás das pastas, " + balas("arq", 10)','"Atrás das pastas, " + balas("arq", 10) + " E mais " + cart(5)'),
("func meta() -> void:","""func pegaRoupa() -> String:
	var s := "Dentro de uma caixa de sapato, " + balas("roupa", 8)
	if tem("esc"): return s + " E mais " + cart(6)
	ganhaEsc(); dep = func(): UI.dica("Abra a MALETA para trocar de arma", 6)
	return "Encostada atrás dos casacos, uma escopeta de bombear, carregada. " + s + " E mais 10 cartuchos."

func meta() -> void:"""),
("pente = Luta.h.pente, hp","pente = Luta.h.pente, arma = Luta.h.arma, pc = Luta.h.pc, rc = Luta.h.rc, hp"),
("h.pente = int(o.pente);","h.pente = int(o.pente); h.arma = int(o.get(\"arma\", 0)); h.pc = int(o.get(\"pc\", 0)); h.rc = int(o.get(\"rc\", 0));"),
])
ed('telas.gd',[
("var bAj: Botao; var bSom: Botao\n","var bAj: Botao; var bSom: Botao; var bMala: Botao; var malaT: TextureRect; var vaos: Array = []; var malaN: Label\n"),
('caderno, 14)\n	for b in [bTc, bMp, bGn, bAj, bCad]: topo','caderno, 14); bMala = Botao.new("MALETA" if toque else "M: MALETA", maleta, 14)\n	for b in [bTc, bMp, bGn, bAj, bMala, bCad]: topo'),
("	if not estreito: topo.move_child(bMp, 1)\n","	if not estreito: topo.move_child(bMp, 1)\n	if bGn.get_parent() != (ajB if estreito else topo): bGn.reparent(ajB if estreito else topo, false)\n	if not estreito: topo.move_child(bGn, 2)\n"),
("	for b in [bTc, bMp, bGn, bAj, bCad]: b.l.label","	for b in [bTc, bMp, bGn, bAj, bMala, bCad]: b.l.label"),
("	# caderno\n","""	# maleta das armas
	v = nova("mala", "#06070ac4"); v.add_child(centro(rot("Maleta", 18, "#e2c27a", true))); malaT = TextureRect.new(); malaT.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; malaT.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; malaT.mouse_filter = Control.MOUSE_FILTER_IGNORE; v.add_child(centro(malaT))
	for i in 2: var b := Botao.new("", func(): pegaArma(i)); malaT.add_child(b); vaos.append(b)
	malaN = texto(""); malaN.custom_minimum_size.y = 44; v.add_child(malaN); v.add_child(linha([Botao.new("FECHAR", maleta)]))
	# caderno
"""),
('vidaR.draw_rect(Rect2(i * 13 - 1, 0, 12, 12), D.cor("#0d0d11"), false, 1)\n','vidaR.draw_rect(Rect2(i * 13 - 1, 0, 12, 12), D.cor("#0d0d11"), false, 1)\n	if Luta.h.arma:\n		for i in Luta.TUBO: vidaR.draw_rect(Rect2(i * 11, 15, 8, 11), D.cor("#a5362c" if i < Luta.h.pc else "#33343a")); vidaR.draw_rect(Rect2(i * 11, 23, 8, 3), D.cor("#d8b25a" if i < Luta.h.pc else "#33343a"))\n		return\n'),
('for n in ["fala", "painel", "cader", "ganhou", "fim", "comeco"]','for n in ["fala", "painel", "cader", "mala", "ganhou", "fim", "comeco"]'),
('[["CABANA", func(): Hist.limpa(); Hist.casa()]]' if 0 else '["CABANA", func(): Hist.limpa(); Hist.casa()]','["CABANA", func(): Hist.limpa(); Hist.casa(); daEsc()]'),
("func cheia() -> void:","""## a maleta: toca na arma e ela vai para a mao
func maleta() -> void:
	Luta.toca1()
	if Hist.lendo != "":
		if Hist.lendo == "mala": Som.toca("trava"); Hist.fecha()
		return
	if Hist.AB or Hist.tr != null or Luta.h.m == "morre": return
	Hist.lendo = "mala"; Hist.leT = D.agora(); Luta.solta(); Som.toca("trava"); mostraMala(); tampa.mala.visible = true
func mostraMala() -> void:
	var tem: bool = Hist.tem("esc"); malaT.texture = D.tex("mala1" if tem else "mala0"); var px := get_window().content_scale_factor; var e := maxf(1, floorf(minf(tam.x * .96 * px / 256, (tam.y - 170) * px / 176))) / px; malaT.custom_minimum_size = Vector2(256, 176) * e
	var V := [Rect2(24, 100, 64, 52), Rect2(24, 57, 208, 36)]; var h = Luta.h
	for i in 2:
		var b: Botao = vaos[i]; b.visible = i == 0 or tem; b.position = V[i].position * e; b.custom_minimum_size = V[i].size * e; b.size = V[i].size * e; var s := StyleBoxFlat.new(); s.bg_color = Color.TRANSPARENT; s.border_color = D.cor("#e2c27a"); s.set_border_width_all(2 if h.arma == i else 0); b.add_theme_stylebox_override("panel", s)
	malaN.text = ("Na mão: %s." % ("escopeta" if h.arma else "pistola")) + "\\nPistola %d + %d" % [h.pente, h.res] + ("   Escopeta %d + %d" % [h.pc, h.rc] if tem else "")
func pegaArma(i: int) -> void: Luta.troca(i); mostraMala()
func daEsc() -> void:   # so no link de teste: comeca com a escopeta na maleta
	if not Hist.tem("esc"): Hist.ganhaEsc(); Hist.dep = func(): dica("A escopeta está na MALETA. Toque nela para trocar de arma" if toque else "A escopeta está na maleta. Aperte M, ou 1 e 2 para trocar", 8)
func cheia() -> void:"""),
('bCad.visible = not ab;','bCad.visible = not ab; bMala.visible = not ab;'),
('"Reserva %d" % h.res','("Cartuchos %d" if h.arma else "Reserva %d") % Luta.reserva()'),
('	for n in ["fala", "painel", "cader", "ganhou", "comeco", "abre"]:\n','	for n in ["fala", "painel", "cader", "mala", "ganhou", "comeco", "abre"]:\n'),
("KEY_I, KEY_C, KEY_Q]: return","KEY_I, KEY_C, KEY_Q, KEY_M, KEY_1, KEY_2]: return"),
('KEY_Q and Hist.lendo == "cad":','KEY_Q and Hist.lendo == "cad" or k == KEY_M and Hist.lendo == "mala":'),
("""		elif ok and Hist.lendo == "fala": Hist.usa()
""","""		elif Hist.lendo == "mala" and k in [KEY_1, KEY_2]: pegaArma(int(k == KEY_2))
		elif ok and Hist.lendo == "fala": Hist.usa()
"""),
("		KEY_Q: caderno(); return\n","		KEY_Q: caderno(); return\n		KEY_M: maleta(); return\n		KEY_1: Luta.troca(0); return\n		KEY_2: Luta.troca(1); return\n"),
('if Hist.lendo in ["fala", "pz", "cad"]:','if Hist.lendo in ["fala", "pz", "cad", "mala"]:'),
])
