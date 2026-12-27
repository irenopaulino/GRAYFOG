extends TesteBase
## o lago inteiro: andar, bater na colisao da Godot, falas e ida para a cabana
func roda() -> void:
	var n := "%d" % UI.tam.x; ok("chegou", Hist.k == "beira" and Hist.lendo == "fala"); await s(.5); await tira("lgA" + n); await fala(); await s(.3); await tira("lgB" + n)
	ok("carro barra", not Mundo.lago.cabe(150, 225)); ok("chao livre", Luta.livre(262, 178)); var h = Luta.h
	await usa("lg_bolsa"); ok("bolsa espera o corpo", not Hist.tem("lg2") and Hist.lendo == "fala"); await fala(); await usa("lg_carro"); ok("carro espera", Hist.k == "beira"); await fala()
	await usa("lg_corpo"); ok("corpo", Hist.tem("lg1")); await tira("lgC" + n); await fala(); ok("hematoma", Hist.lendo == "fala"); await fala(); await fala(); await s(.2); ok("solto", Hist.lendo == "")
	h.st = "par"; var y0: float = h.y; tecla(KEY_W); await s(1.2); tecla(KEY_W, false); ok("parou antes do corpo %.0f>%.0f" % [y0, h.y], h.y >= 147.9); await tira("lgD" + n)
	await usa("lg_bolsa"); await fala(); ok("papel", Hist.tem("lg2")); await fala(); await s(.2); await tira("lgE" + n); ok(Hist.obj, "antigo" in Hist.obj)
	await usa("lg_carro"); await s(1); ok("cabana", Hist.k == "sala")
