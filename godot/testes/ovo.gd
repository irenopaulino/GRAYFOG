extends TesteBase
## abertura e o ovo inteiro
func roda() -> void:
	ok("abertura", Hist.lendo == "abre")
	UI.abreU = -1e9
	for i in 3: await tap(UI.tam / 2); await s(1.5)
	await s(1); ok("na kitnet", Hist.k == "kit" and Hist.lendo == ""); await tira("kit%d" % UI.tam.x); await usa("ab_dip"); ok("diploma", Hist.lendo == "fala"); await tira("fala%d" % UI.tam.x); await fala(); await usa("ab_fogao"); await s(.5); ok("ovo", Pz.nome == "ovo"); var J = Pz.atual()
	await tira("ovo1%d" % UI.tam.x); await puxa(pz(212, 134), pz(245, 122), .9); ok("aceso %.2f" % J.fogo, J.aceso)
	var n := 0
	toque(pz(J.o.x, J.o.y), true); await s(.05); arrasto(pz(170, 40)); await s(.1); var q := Vector2(170, 40)
	while J.st == 1 and n < 60: n += 1; q = Vector2(140 + 26 * cos(n * .5), 52 - 12 * cos(n * .5)); arrasto(pz(q.x, q.y)); await get_tree().process_frame
	ok("rachou em %d" % n, J.st == 2)
	for i in 12: arrasto(pz(lerpf(q.x, 112, i / 11.0), lerpf(q.y, 68, i / 11.0))); await get_tree().process_frame
	toque(pz(112, 68), false); await s(.1); ok("na frigideira", J.st == 3); var t := 0.0
	while J.c[0] < .75 and t < 20: await s(.1); t += .1
	await tira("ovo2%d" % UI.tam.x); toque(pz(150, 112), true); await s(.05)
	for i in 8: arrasto(pz(150 + 10 * sin(i * 2.0), 112)); await get_tree().process_frame
	ok("soltou %.2f" % J.gruda, J.gruda < .6)
	for i in 6: arrasto(pz(150, 112 - i * 9)); await get_tree().process_frame
	await s(.12); ok("no ar", J.ar != null); await tira("ovo3%d" % UI.tam.x); toque(pz(150, 60), false); await s(1.5); ok("virou %s forca %.0f" % [J.virou, J.vp], J.virou or J.st != 3); await s(2)
	if J.st == 3: await puxa(pz(150, 112), pz(80, 100), .4, false); await s(1); toque(pz(80, 100), false)
	ok("servido", J.st >= 4); await tira("ovo4%d" % UI.tam.x); await s(3); ok("fala final: " + UI.falaS.text, Hist.lendo == "fala"); await fala(); await s(.2); ok("telefone toca", Hist.tem("toca") and "telefone" in Hist.obj); await tira("tel1%d" % UI.tam.x); await usa("ab_fogao"); ok("fogao espera", Hist.lendo == "fala"); await fala(); await usa("ab_tel"); ok("atendeu", Hist.lendo == "fala" and not Hist.tem("toca")); await tira("tel2%d" % UI.tam.x)
	for i in 4: ok("ainda em casa", Hist.k == "kit"); await fala(); await s(.1)
	await s(1); ok("chegou no lago", Hist.k == "beira" and Hist.lendo == "fala"); await tira("tel3%d" % UI.tam.x); await fala(); await s(.2); ok("solto no lago", Hist.lendo == "" and Hist.obj == "Veja o corpo")
