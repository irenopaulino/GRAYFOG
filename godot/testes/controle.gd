extends TesteBase
## alavanca e botoes: posicao, andar pela alavanca, apertar, mirar, gazua sem cobrir
func roda() -> void:
	var n := "%d" % UI.tam.x; Hist.apagaSalvo(); Hist.limpa(); Hist.casa(); await s(.3); await fala(); await s(.4); await tira("ct_a" + n); var T := Rect2(Vector2.ZERO, UI.tam); var L := [UI.bA, UI.bM, UI.bC, UI.bAcao]
	for b in L:
		ok("dentro da tela", T.encloses(b.get_global_rect()))
		for c in L: if b != c: ok("sem encostar", b.get_global_rect().get_center().distance_to(c.get_global_rect().get_center()) > (b.size.x + c.size.x) / 2 + 3)
	var c0: Vector2 = UI.ctl.casa; var x0: float = Luta.h.x; toque(c0 + Vector2(-30, 0), true); await s(.5); ok("alavanca anda para a esquerda (%.0f)" % (Luta.h.x - x0), Luta.h.x < x0 - 8); await tira("ct_b" + n); arrasto(c0 + Vector2(120, 0)); await s(.8); var x1: float = Luta.h.x; arrasto(c0 + Vector2(40, 0)); await s(.4); ok("vira rapido", Luta.h.x < x1); toque(c0, false); await s(.4); ok("parou", Luta.dedo == null)
	toque(UI.bC.get_global_rect().get_center(), true); await s(.1); ok("afundou e corre", UI.bC.baixo and Luta.corre); await tira("ct_c" + n); toque(UI.bC.get_global_rect().get_center(), false); await s(.1); ok("subiu", not UI.bC.baixo)
	UI.quadro(0); if Hist.foco: ok("nome livre", UI.acaoL.visible and T.encloses(UI.acaoL.get_global_rect()) and not UI.acaoL.get_global_rect().intersects(Rect2(UI.ctl.casa - Vector2.ONE * UI.ctl.raio(), Vector2.ONE * 2 * UI.ctl.raio())))
	await tap(UI.bM.get_global_rect().get_center()); await s(.4); ok("mira", Luta.h.m == "mira" and UI.bM.ligado); await tira("ct_d" + n); await tap(UI.bA.get_global_rect().get_center()); await s(.1); ok("atirou", Luta.h.pente == 7); await tap(UI.bM.get_global_rect().get_center()); await s(.4); ok("baixou", Luta.h.m == "")
	Hist.entra("cozinha"); Hist.acha("zg"); Hist.abre("gazua"); await s(.4); await tira("ct_g" + n); ok("gazua livre", not UI.pzM.get_global_rect().intersects(UI.bC.get_global_rect()) and not UI.pzB.get_global_rect().intersects(UI.bA.get_global_rect())); Hist.fecha(); await s(.2)
	ok("alavanca livre", UI.ctl.casa.x + UI.ctl.raio() < minf(UI.bC.position.x, UI.bM.position.x) - 3)
	Hist.beira(); await s(.4); await fala(); await usa("lg_sapato"); await fala(); await s(.3); await tira("ct_l" + n); ok("no lago so alavanca e mao", UI.ctl.visible and not UI.nav.visible and UI.bAcao.visible)
