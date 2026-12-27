extends Node
## Comeco e laco principal. As partes ficam em codigo/, os jogos dentro do jogo em jogos/
var pv := Vector2i.ZERO
func _ready() -> void:
	var a := OS.get_cmdline_user_args(); var hash = UI.js("location.hash")
	if "--lago" in a or (hash is String and "lago" in hash): Hist.beira()
	elif "--casa" in a or (hash is String and "casa" in hash): Hist.casa()
	elif OS.has_feature("web") or "--menu" in a: Hist.beira(); UI.escolhe()
	else: Hist.comecaAb()
	UI.arruma()
	if OS.has_feature("web") and hash is String and "teste" in hash: add_child(load("res://testes/espia.gd").new())
	for s in a:
		if s.begins_with("--teste="): add_child(load("res://testes/%s.gd" % s.substr(8)).new())
func _process(d: float) -> void:
	var dt := minf(.05, d); Hist.passa(dt)
	if Hist.lendo == "pz": Pz.quadro(dt)
	if not (Hist.lendo != "" and not Hist.solto()) and not (Hist.tr != null and Hist.tr.t < .3): Luta.quadro(dt)
	# com um joguinho aberto por cima, a casa fica parada
	var parada: bool = Hist.lendo == "pz" and not Hist.solto() and Pz.T0 > .4 and pv == get_window().size
	Mundo.vp.render_target_update_mode = SubViewport.UPDATE_DISABLED if parada else SubViewport.UPDATE_ALWAYS
	if not parada: Mundo.desenha(dt); pv = get_window().size
	UI.quadro(dt)
