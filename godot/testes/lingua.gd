extends TesteBase
## abre em ingles, troca de lingua no comeco e nos ajustes, guarda a escolha e volta
func acha(p: Node, txt: String) -> Vector2:
	for b in UI.botoes:
		if is_instance_valid(b) and b.l.text == txt and p.is_ancestor_of(b): return b.get_global_rect().get_center()
	return Vector2.ZERO
func roda() -> void:
	var n := "%d" % UI.tam.x; const B := "IDIOMA: PORTUGUÊS"
	ok("sem traducao fica igual", D.t("Fischer") == "Fischer"); DirAccess.remove_absolute(ProjectSettings.globalize_path("user://ajustes.json")); D.fala("en"); Mundo.le(); ok("padrao ingles", D.lingua == "en" and D.t("Sala") == "Living room")
	UI.escolhe(); await s(.2); await tira("li_menu" + n); await tap(acha(UI.tampa.comeco, B)); ok("menu em portugues", D.lingua == "pt" and D.t("Sala") == "Sala"); await tira("li_menupt" + n)
	D.fala("en"); Mundo.le(); ok("escolha guardada", D.lingua == "pt"); await tap(acha(UI.tampa.comeco, "CABANA")); await s(.4); await fala(); await s(.4); await tira("li_jogopt" + n)
	await tap(UI.bAj.get_global_rect().get_center()); await s(.2); ok("painel cabe", UI.caixaAj.get_global_rect().end.y <= UI.tam.y); await tap(acha(UI.caixaAj, B)); await s(.1); ok("voltou ao ingles", D.lingua == "en"); await tira("li_aj" + n); await tap(UI.bAj.get_global_rect().get_center())
	await tap(UI.bMala.get_global_rect().get_center()); await s(.2)
	var onde: Vector2 = UI.mala.global_position
	for m in Maleta.ITEM:
		UI.mala.sel = m; UI.dizMala(); await tira("li_mala_%s%s" % [m, n]); ok("maleta cabe " + m, UI.malaC.get_global_rect().end.y <= UI.tam.y and UI.mala.global_position == onde)
	Hist.fecha(); await s(.2)
	# toda fala da casa, em ingles, sem sobra e dentro da tela
	for k in Hist.pontos:
		for p in Hist.pontos[k]:
			confereT(D.t(p.nome))
	for q in ["casaco", "janela", "lampiao", "estante", "caixas", "tel", "cabide", "foto1", "calend", "roupa", "pia", "fogao", "gelo", "armario", "pote", "ejan", "maq", "arq", "elivro", "ab_sofa", "lg_corpo", "lg_bolsa"]:
		var t := Hist.examina(q); Hist.dep = Callable(); confereT(D.t(t)); Hist.fala("Sala", t); await s(.02); ok("cabe " + q, UI.falaC.get_global_rect().position.y > 0 and UI.falaC.get_global_rect().end.x <= UI.tam.x); Hist.fecha()
	Hist.fala("Quarto", Hist.pegaRoupa()); await tira("li_fala" + n); Hist.dep = Callable(); Hist.fecha(); UI.caderno(); await s(.2); await tira("li_cad" + n)
	Mundo.guarda(); print("trocas ", D.t("%d na maleta"))
func confereT(v: String) -> void:
	if RegEx.create_from_string("[ãõçáéíóúâêôà]").search(v): ok("ingles: " + v, false)
