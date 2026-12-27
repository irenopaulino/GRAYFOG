extends TesteBase
## luz e fisica da Godot; mede quanto o codigo pesa por quadro
func roda() -> void:
	Hist.apagaSalvo(); Hist.limpa(); Hist.casa(); await s(.3); await fala(); Hist.entra("corredor"); Luta.h.x = 150; Luta.h.d = 1; Luta.poe(250, 166); await s(.4); await tira("f_sombra"); Luta.mirT = true; await s(.4); Luta.h.oy = -30; Luta.pede = true; await get_tree().process_frame; await get_tree().process_frame; Luta.clar = 1; await tira("f_clarao"); Luta.clar = 0
	for i in 4: await s(.4); Luta.pede = true
	ok("capsulas no ar", Mundo.capsulas.size() >= 4); await s(2.5); Luta.mirT = false; limpaZ(); await s(.3); await tira("f_capsulas"); var c = Mundo.capsulas[0]; ok("parou no chao %.1f/%.1f" % [c.b.position.y, c.piso], absf(c.b.position.y - c.piso) < 4); var x: float = c.b.position.x; Luta.h.y = c.piso / 1.5; await anda(x / 1.5 - 40); await anda(x / 1.5 + 50); ok("chutou %.0f -> %.0f" % [x, c.b.position.x], absf(c.b.position.x - x) > 4)
	for i in 4: Luta.poe(200 + i * 40, 150 + i * 10)
	await s(.3); var t := Time.get_ticks_usec()
	for i in 200: Luta.quadro(.016)
	var a := Time.get_ticks_usec(); Luta.h.hp = 6
	for i in 200: Mundo.desenha(.016); UI.quadro(.016)
	print("codigo por quadro: luta %.2f ms, desenho %.2f ms" % [(a - t) / 200000.0, (Time.get_ticks_usec() - a) / 200000.0])
