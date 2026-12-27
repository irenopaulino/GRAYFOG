extends Node
## So para testes na web (#teste): conta como o jogo esta
var q := 0; var t0 := 0.0; var pior := 0.0
func _process(d: float) -> void:
	q += 1; t0 += d; pior = maxf(pior, d)
	if t0 < .25: return
	var o := {k = Hist.k, x = Luta.h.x, y = Luta.h.y, lendo = Hist.lendo, pz = Pz.nome, foco = Hist.foco.k if Hist.foco else "", f = Hist.f.keys(), fps = q / t0, pior = pior * 1000, K = Mundo.K, tam = [UI.tam.x, UI.tam.y], m = Luta.h.m}
	JavaScriptBridge.eval("window.__e=%s" % JSON.stringify(o)); q = 0; t0 = 0; pior = 0
