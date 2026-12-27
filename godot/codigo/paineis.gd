extends Node
## Janela onde os jogos dentro do jogo rodam.
const LISTA := ["relogio", "gazua", "forca", "cofre", "foto", "pedras", "fita", "mural", "ovo"]
var J := {}
var nome := ""
var vp := SubViewport.new()
var tela := Pincel.new()
var T0 := 0.0; var mexeu := false; var PD = null; var senha := 0
func _ready() -> void:
	vp.render_target_update_mode = SubViewport.UPDATE_DISABLED; vp.disable_3d = true; vp.canvas_item_default_texture_filter = Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST; vp.gui_disable_input = true
	add_child(vp); vp.add_child(tela); tela.f = desenha; novos()
func novos() -> void:
	for n in LISTA: J[n] = load("res://jogos/%s.gd" % n).new(); J[n].g = tela
func atual() -> Joguinho: return J.get(nome)
func abre(n: String) -> void:
	nome = n; T0 = 0; mexeu = false; PD = null; senha += 1; var P := atual(); vp.size = Vector2i(P.w, P.h) * P.esc; tela.scale = Vector2.ONE * P.esc; vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	P.fim = 0.0; P.ini(); UI.painel(P); Som.toca("painel")
func fecha() -> void: nome = ""; PD = null; senha += 1; vp.render_target_update_mode = SubViewport.UPDATE_DISABLED
func depois(s: float, fn: Callable) -> void:
	var q := senha
	Hist.depois(s, func():
		if q == senha and Hist.lendo == "pz": fn.call())
func quadro(dt: float) -> void:
	if nome == "": return
	T0 += dt; atual().passo(dt); tela.queue_redraw()
func desenha(_g: Node2D) -> void:
	var P := atual()
	if P == null: return
	P.des(T0)
	if not mexeu and T0 > .8:
		var d := P.demo(fmod(T0 - .8, 2.6) / 2.6)
		if d.size(): P.mao(d[0], d[1], d[2])
func baixa(p: Vector2) -> void: mexeu = true; PD = {p = p, o = p, t = D.agora()}; atual().baixa(p.x, p.y)
func move(p: Vector2) -> void:
	if PD == null: return
	var a: Vector2 = PD.p; PD.p = p; atual().move(p.x, p.y, p.x - a.x, p.y - a.y)
func solta() -> void:
	if PD == null: return
	var q: Dictionary = PD; PD = null; atual().solta(q.p.x, q.p.y, q.p.distance_to(q.o) < 4 and D.agora() - q.t < 400)
