extends TesteBase
## tiro, recarga, faca, dano, morte e volta, salvar e abrir de novo
func roda() -> void:
	Mundo.MP = true; Mundo.ajusta(); Hist.apagaSalvo(); Hist.limpa(); Hist.casa(); await s(.3); await fala(); Hist.entra("cozinha"); Hist.pos = [200.0, 162.0, 1]; Luta.h.x = 200; Luta.h.d = 1
	Luta.poe(330, 164); var z = Luta.zs[0]; await tap(UI.bM.get_global_rect().get_center()); await s(.4); ok("mirando", Luta.h.m == "mira"); await tira("mira%d" % UI.tam.x)
	for i in 5:
		var L: Dictionary = Luta.laser(); var cb: Array = D.ZC[Luta.qz(z)]; var alvo := Vector2(z.x * 1.5 + z.d * (cb[0] + D.OX), z.y * 1.5 + cb[1] + 14 + D.OY); var k: float = Mundo.K / get_window().content_scale_factor / 1.25; var a := UI.tam * Vector2(.7, .4); await puxa(a, a + (alvo - Vector2(Luta.h.x * 1.5 + Luta.h.ox, Luta.h.y * 1.5 + Luta.h.oy)) * k, .1); await s(.1); await tap(UI.bA.get_global_rect().get_center())
		if i == 0: await tira("tiro%d" % UI.tam.x)
		await s(.3)
	ok("balas gastas", Luta.h.pente == 3); ok("zumbi ferido (%d)" % z.hp, z.hp < 3); ok("zumbi morto", z.a == "die"); await tap(UI.bC.get_global_rect().get_center()); await s(2); ok("recarregou (%d/%d)" % [Luta.h.pente, Luta.h.res], Luta.h.pente == 8); await tira("morto%d" % UI.tam.x)
	await tap(UI.bM.get_global_rect().get_center()); await s(.3); Luta.poe(Luta.h.x + 45, Luta.h.y); var y = Luta.zs[-1]; await s(.3); await tap(UI.bA.get_global_rect().get_center()); await s(.35); ok("lanterna acertou", y.hp < 3); await tira("faca%d" % UI.tam.x)
	Hist.acha("e1"); Hist.salva(); var hp0: int = Luta.h.hp; var t := 0.0
	while Luta.h.hp == hp0 and t < 9: await s(.1); t += .1
	ok("levou dano", Luta.h.hp < hp0); Luta.h.hp = 1; t = 0
	while Luta.h.m != "morre" and t < 12: await s(.1); t += .1
	ok("morreu", Luta.h.m == "morre"); await s(2); await tira("morreu%d" % UI.tam.x); await tap(UI.tam / 2); await s(.3); ok("voltou", Luta.h.hp == 6 and Luta.h.m == "")
	Hist.salva(); Hist.limpa(); Hist.casa(); ok("abriu salvo", Hist.k == "cozinha" and Hist.tem("e1") and Luta.vivos() == 1); await s(.3); await tap(UI.bCad.get_global_rect().get_center()); await s(.2); ok("caderno", Hist.lendo == "cad"); await tira("cader%d" % UI.tam.x); await s(.2)
	for b in UI.botoes:
		if is_instance_valid(b) and b.l.text == "FECHAR": await tap(b.get_global_rect().get_center())
	ok("fechou", Hist.lendo == ""); await tap(UI.bAj.get_global_rect().get_center()); await s(.1); ok("ajustes", UI.caixaAj.visible); await tap(UI.barras[1].global_position + Vector2(200, 12)); await tira("aj%d" % UI.tam.x); Mundo.AJ = Mundo.PAD.duplicate(true); Mundo.ajusta(); await tap(UI.bMp.get_global_rect().get_center()); ok("shader", not Mundo.MP); await tap(UI.bAj.get_global_rect().get_center()); await s(.2); await tira("shader%d" % UI.tam.x); Mundo.MP = true; Mundo.ajusta()
