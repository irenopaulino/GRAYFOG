extends TesteBase
func roda() -> void:
	Hist.casa(); await s(.6); await fala(); await s(.4); await tira("m2S"); Hist.comecaAb(); await s(.3); UI.tampa.abre.visible = false; Hist.lendo = ""; await s(1.2); await tap(UI.bAj.get_global_rect().get_center()); await s(.3); print("aj ", UI.caixaAj.visible, UI.topo.visible, UI.caixaAj.get_global_rect(), " lendo=", Hist.lendo, " aj=", UI.bAj.get_global_rect()); ok("ajustes na casa", UI.caixaAj.visible and UI.topo.visible and UI.caixaAj.get_global_rect().end.y <= UI.tam.y); await tira("m2K")
