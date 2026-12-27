extends TesteBase
func roda() -> void:
	var n := "%dx%d" % [UI.tam.x, UI.tam.y]; await s(.4); await tira("mnF" + n); await fala(); await fala(); await s(.3); await tira("mnA" + n)
	print("topo ", UI.topo.visible, UI.topo.get_global_rect(), " aj ", UI.bAj.get_global_rect()); await tap(UI.bAj.get_global_rect().get_center()); await s(.3); print("painel ", UI.caixaAj.visible, UI.caixaAj.get_global_rect()); await tira("mnB" + n)
