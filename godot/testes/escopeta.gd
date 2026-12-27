extends TesteBase
## escopeta: maleta, troca, tiro que joga longe, bomba, recarga cartucho a cartucho, salvar
func mira(z) -> void:
	var L: Dictionary = Luta.laser(); var cb: Array = D.ZC[Luta.qz(z)]; Luta.h.ox += z.x * 1.5 + z.d * (cb[0] + D.OX) - L.p.x; Luta.h.oy += z.y * 1.5 + cb[1] + 26 + D.OY - L.p.y; Luta.h.ox = z.x * 1.5 - Luta.h.x * 1.5
func q(x: float, y: float) -> Vector2: return UI.mala.global_position + (Vector2(x, y) * 28 + Vector2(12, 12)) * UI.mala.esc_
func grade() -> void:
	var M = UI.mala; print(M.lug); ok("todos na grade", M.lug.size() == 5 - int(Luta.h.res == 0)); var e: Array = M.lug.esc.duplicate(); await tap(q(e[0] + 4, e[1] + 1)); ok("escolheu", M.sel == "esc"); await tap(UI.bEq.get_global_rect().get_center()); ok("na mao", Luta.h.arma == 1)
	var l: Array = M.lug.lan.duplicate(); await puxa(q(l[0] + .5, l[1] + .5), q(.5, 4.5)); ok("arrastou a lanterna", M.lug.lan == [0, 4, 0]); await puxa(q(.5, 4.5), q(e[0] + 2, e[1] + .5)); ok("ocupado volta", M.lug.lan == [0, 4, 0])
	for m in ["bal", "car"]:
		await tap(q(M.lug[m][0] + 1, M.lug[m][1] + .5)); await s(.1); ok("caixa grande " + m, M.sel == m and UI.malaG.visible and UI.malaC.get_global_rect().end.y <= UI.tam.y and UI.malaC.get_global_rect().position.y >= 0); await tira("caixa_%s%d" % [m, int(UI.tam.x)])
	var p: Array = M.lug.pis.duplicate(); toque(q(p[0] + .5, p[1] + .5), true); await s(.05); arrasto(q(6, 3)); await s(.1); await s(.1); arrasto(q(5, 1)); await s(.05); await tira("malaD%d" % int(UI.tam.x)); arrasto(q(2.6, .5)); await s(.05); toque(q(2.6, .5), false); await s(.1); ok("arrastou a pistola", M.lug.pis != p); await tap(UI.bGi.get_global_rect().get_center()); ok("girou", M.lug.pis[2] == 1)
func roda() -> void:
	Mundo.MP = true; Mundo.ajusta(); Hist.apagaSalvo(); Hist.limpa(); Hist.casa(); await s(.3); await fala(); Hist.entra("cozinha"); Hist.pos = [200.0, 162.0, 1]; Luta.h.x = 180; Luta.h.d = 1; var W := int(UI.tam.x)
	Luta.troca(1); ok("sem escopeta nao troca", Luta.h.arma == 0); await tap(UI.bMala.get_global_rect().get_center()); await s(.3); ok("maleta abriu", Hist.lendo == "mala"); await tira("malaA%d" % W); ok("sem escopeta na grade", not UI.mala.lug.has("esc")); UI.maleta(); await s(.3); ok("maleta fechou", Hist.lendo == "")
	var t0: String = Hist.examina("roupa"); print(t0); ok("achou no guarda-roupa", Hist.tem("esc") and Luta.h.pc == 5 and Luta.h.rc == 10)
	await tap(UI.bMala.get_global_rect().get_center()); await s(.3); await grade(); await tira("malaB%d" % W); UI.maleta(); await s(.3)
	Luta.poe(262, 163); Luta.poe(285, 156); var z = Luta.zs[0]; var z2 = Luta.zs[1]; await tap(UI.bM.get_global_rect().get_center()); await s(.3); ok("mirando", Luta.h.m == "mira"); var Li: Dictionary = Luta.laser(); ok("comeca reta (nm %d, cai %.1f)" % [Luta.h.nm, Li.p.y - Li.o.y], Luta.h.nm == 9 and absf(Li.p.y - Li.o.y) < 6); mira(z); await s(.1); await tira("esc0_%d" % W); var x0: float = z.x
	Luta.ataca(); await tira("esc1_%d" % W); ok("gastou 1", Luta.h.pc == 4); var am := 0.0
	for i in 4: await s(.08); am = maxf(am, z.alt); await tira("esc%d_%d" % [i + 2, W])
	await s(1.6); ok("voou (altura %.0f)" % am, am > 5); ok("longe (%.0f)" % (z.x - x0), z.x - x0 > 50); ok("morto", z.a == "die"); ok("o de tras tambem levou (%d, x %.0f)" % [z2.hp, z2.x], z2.hp < 3); ok("dentro da sala", z.x <= 401 and z2.x <= 401); ok("poca", z.poca); await tira("esc6_%d" % W)
	limpaZ(); Luta.zs.clear()
	for i in 2: Luta.ataca(); await s(.75)
	ok("gastou 3 (%d)" % Luta.h.pc, Luta.h.pc == 2); await tap(UI.bC.get_global_rect().get_center()); await s(.2); ok("recarregando", Luta.h.m == "rec"); await tira("escR_%d" % W); await s(1.8); ok("cheia (%d/%d)" % [Luta.h.pc, Luta.h.rc], Luta.h.pc == 5 and Luta.h.rc == 7)
	Luta.h.rc = 0; Luta.h.pc = 1; Luta.ataca(); await s(.8); Luta.ataca(); await s(.3); ok("vazia nao atira", Luta.h.pc == 0 and Luta.h.m == "mira"); Luta.h.pc = 5
	Luta.poe(384, 164); var y = Luta.zs[-1]; Luta.h.x = 110; await s(.1); mira(y); Luta.ataca(); await s(.4); ok("de longe fere menos (hp %d, %s)" % [y.hp, y.a], y.hp > 0 and y.hp < 3); await s(2.6); ok("levantou (%s)" % y.a, y.a != "derr" and y.alt == 0)
	Luta.troca(0); await s(.3); ok("pistola", Luta.h.arma == 0); Luta.ataca(); await s(.3); ok("pistola atira", Luta.h.pente == 7); Luta.troca(1); Hist.salva(); Hist.limpa(); Hist.casa(); ok("grade salva %s" % UI.mala.lug, UI.mala.lug.get("lan") == [0, 4, 0]); ok("salvou", Hist.tem("esc") and Luta.h.arma == 1 and Luta.h.pc == 4)
