extends TesteBase
## fase inteira pela tela, com o dedo: do casaco ate a porta da frente
func porta(l: int, para: String) -> void:
	var t := 0.0; var o := Vector2(UI.tam.x * .2, UI.tam.y * .7)
	limpaZ(); toque(o, true); await get_tree().process_frame
	while Hist.k != para and t < 14: arrasto(o + Vector2(45 * l, 12 * signf(162 - Luta.h.y) if absf(162 - Luta.h.y) > 4 else 0.0)); await get_tree().process_frame; t += get_process_delta_time()
	toque(o, false); ok("porta para " + para, Hist.k == para); await s(.7); limpaZ()
func roda() -> void:
	Hist.apagaSalvo(); Hist.limpa(); Hist.casa(); await s(.4); await fala()
	Engine.time_scale = 1.0
	await usa("casaco"); await fala(); ok("engrenagem 1", Hist.tem("e1"))
	await porta(1, "corredor"); await usa("pq"); await s(.8); ok("quarto", Hist.k == "quarto"); await usa("cama"); await fala(); ok("engrenagem 2", Hist.tem("e2")); await usa("foto1"); await fala(); ok("foto 1", Hist.tem("foto1"))
	await porta(-1, "corredor"); await s(1.2); ok("zumbi entrou", Luta.zs.size() > 0); await porta(1, "cozinha"); await usa("pia"); await fala(); ok("engrenagem 3", Hist.tem("e3"))
	await porta(-1, "corredor"); await porta(-1, "sala"); await usa("relogio"); await s(.3); ok("relogio aberto", Pz.nome == "relogio")
	var J = Pz.atual(); await tira("p_relogio" + str(int(UI.tam.x)))
	for q in resolveRelogio(J): await puxa(pz(J.B[q[0]][0], J.B[q[0]][1]), pz(J.P[q[1]][0], J.P[q[1]][1]), .12)
	await tira("p_relogio2" + str(int(UI.tam.x))); ok("relogio andou", J.ok); await s(3); await fala(); await s(.3); ok("dois zumbis", Luta.zs.size() == 2); limpaZ(); ok("gazuas", Hist.tem("chaveA"))
	await porta(1, "corredor"); await porta(1, "cozinha"); await usa("alca"); await s(.3); ok("gazua aberta", Pz.nome == "gazua"); J = Pz.atual()
	for v in 14:
		if J.fim or Hist.lendo != "pz": break
		var i: int = J.vez(); var x: float = J.X(i); toque(pz(x, 90), true); await s(.05); var t := 0.0
		while t < 4 and J.at == i and J.c[i].a < J.c[i].f - .3: await get_tree().process_frame; t += get_process_delta_time()
		toque(pz(x, 90), false); await s(.08); limpaZ()
		if v == 1: await tira("p_gazua" + str(int(UI.tam.x)))
	ok("alcapao", Hist.tem("alcap")); await s(2.2); ok("porao", Hist.k == "porao"); limpaZ()
	await usa("forca"); await s(.3); J = Pz.atual(); await tira("p_forca" + str(int(UI.tam.x)))
	for i in 35:
		var n := 0
		while J.r[i] % 4 and n < 4 and not J.fim: await tap(pz(34 + i % 7 * 24, 22 + i / 7 * 22)); n += 1
	ok("luz", Hist.luz); await tira("p_forca2" + str(int(UI.tam.x))); await s(2.2)
	await usa("foto2"); await s(.3); J = Pz.atual(); var ang := -1.57; toque(pz(J.X + cos(ang) * 34, J.Y + sin(ang) * 34), true)
	for i in 4:
		var alvo: float = J.gs[i]; var sg := -1 if i % 2 else 1; var t := 0
		while (alvo + sg * .3 - J.a) * sg > .15 and t < 900 and J.n == i: ang += sg * minf(.05, absf(alvo + sg * .3 - J.a) / 60 * TAU); arrasto(pz(J.X + cos(ang) * 34, J.Y + sin(ang) * 34)); await get_tree().process_frame; t += 1
		if i == 2: await tira("p_cofre" + str(int(UI.tam.x)))
		t = 0
		while J.n == i and t < 200: ang -= sg * .02; arrasto(pz(J.X + cos(ang) * 34, J.Y + sin(ang) * 34)); await get_tree().process_frame; t += 1
	toque(pz(J.X, J.Y), false); await s(1.8); ok("foto 2", Hist.tem("foto2")); await fala()
	await usa("sobe"); await s(.8); await porta(-1, "corredor"); await porta(-1, "sala"); await usa("lareira"); await s(.3); J = Pz.atual(); ok("foto na mesa", Pz.nome == "foto"); await tira("p_foto" + str(int(UI.tam.x)))
	for i in 12:
		var a = J.p.filter(func(q): return q.i == i)[0]
		while a.r != 0: await tap(pz(a.x, a.y))
		var topo = J.p.filter(func(q): return not q.ok); var v: Vector2 = J.alvo(i); if a.ok: continue
		if topo[-1] != a: J.p.erase(a); J.p.append(a)
		await puxa(pz(a.x, a.y), pz(v.x, v.y), .1)
	ok("foto montada", J.fim > 0); await s(2); ok("pedras", Pz.nome == "pedras"); J = Pz.atual(); await tap(UI.pzB.get_child(0).get_global_rect().get_center()); await tira("p_pedras" + str(int(UI.tam.x))); await tap(pz(80, 60))
	for i in 5: await tap(pz(18 + J.PEDRA[i][0], 14.5 + J.PEDRA[i][1]))
	await s(1.6); ok("chave", Hist.tem("chaveE")); await fala(); await porta(1, "corredor"); await s(1.2); limpaZ(); await usa("pe"); await fala(); await usa("pe"); await s(.8); ok("escritorio", Hist.k == "escritorio")
	await usa("fitaP"); await s(.3); J = Pz.atual(); var tt := 0.0
	while J.ch < 1 and tt < 30:
		var a: Array = J.alvo()
		for i in 3: toque(pz(J.X(i), 104 - J.v[i] * 76), true); arrasto(pz(J.X(i), 104 - a[i] * 76)); await get_tree().process_frame; toque(pz(J.X(i), 60), false)
		tt += get_process_delta_time() * 3
		if J.ch > .5 and J.ch < .53: await tira("p_fita" + str(int(UI.tam.x)))
		await get_tree().process_frame
	await s(3.4); ok("fita", Hist.tem("fita")); await fala(); await usa("mural"); await s(.3); J = Pz.atual()
	for i in range(2, 10):
		var a: Array = J.onde(i); await tap(pz(a[0] + 20, a[1] + 25))
		if i == 7: await tira("p_mural" + str(int(UI.tam.x)))
	await s(2.8); ok("mural", Hist.fim == 1); await fala(); await porta(-1, "corredor"); await s(1); limpaZ(); await porta(-1, "sala"); limpaZ(); await usa_sair(); ok("fim da fase", Hist.lendo == "fim"); await tira("fimfase" + str(int(UI.tam.x)))
func usa_sair() -> void:
	await anda(D.mX(3.1)); var o := Vector2(UI.tam.x * .2, UI.tam.y * .6); toque(o, true); await get_tree().process_frame; var t := 0.0
	while Luta.h.y < 194 and t < 5: arrasto(o + Vector2(0, 40)); await get_tree().process_frame; t += get_process_delta_time()
	toque(o, false); await s(.5)
	if Hist.foco: await tap(UI.bAcao.get_global_rect().get_center())
	await s(.3)
func resolveRelogio(J) -> Array:   # procura uma ligacao valida
	return busca(J, [[J.M.x, J.M.y, J.M.r]], [])
func busca(J, C: Array, feito: Array) -> Array:
	var u: Array = C[-1]
	if feito.size() and absf(Vector2(u[0] - J.PO.x, u[1] - J.PO.y).length() - u[2] - J.PO.r) <= .8: return feito
	for i in 7:
		if feito.any(func(f): return f[0] == i): continue
		for k in J.P.size():
			if feito.any(func(f): return f[1] == k): continue
			var p := Vector2(J.P[k][0], J.P[k][1]); var r: int = J.G[i]
			if absf(p.distance_to(Vector2(u[0], u[1])) - u[2] - r) > .8 or p.distance_to(Vector2(J.PO.x, J.PO.y)) < J.PO.r + r - .8: continue
			if C.slice(0, -1).any(func(c): return p.distance_to(Vector2(c[0], c[1])) < c[2] + r - .8): continue
			var o := busca(J, C + [[p.x, p.y, r]], feito + [[i, k]])
			if o.size(): return o
	return []
