class_name TesteBase extends Node
## Ajuda dos testes: dedo e mouse de mentira passam pela mesma entrada do jogador
var erros := 0
func _ready() -> void:
	D.simulado = true; RenderingServer.render_loop_enabled = false   # precisa de --fixed-fps 60
	seed(7); await get_tree().create_timer(.5).timeout; await roda(); print("FIM erros=", erros); get_tree().quit()
func roda() -> void: pass
func s(t: float) -> void: await get_tree().create_timer(t).timeout
func ok(n: String, v: bool) -> void:
	print("ok   " if v else "ERRO ", n)
	if not v: erros += 1
func tira(n: String) -> void:
	RenderingServer.render_loop_enabled = true; confere(n)
	for i in 4: await get_tree().process_frame
	await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("res://../fotos/%s.png" % n); RenderingServer.render_loop_enabled = false
## nenhum texto na tela pode sobrar em portugues quando a lingua e ingles
func confere(n: String) -> void:
	if D.lingua != "en": return
	var P := RegEx.create_from_string("[ãõçáéíóúâêôàÃÕÇÁÉÍÓÚÂÊÔ]"); var K: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://dados/lingua_en.json"))
	for l in UI.R.find_children("*", "Label", true, false) + [UI.pzL]:
		if l.is_visible_in_tree():
			var v: String = D.t(l.text)
			if P.search(v) or K.get(v, v) != v: ok("%s em ingles: %s" % [n, v], false)
func toque(p: Vector2, on: bool, i := 0) -> void: var e := InputEventScreenTouch.new(); e.index = i; e.position = p * get_window().content_scale_factor; e.pressed = on; Input.parse_input_event(e)
func arrasto(p: Vector2, i := 0) -> void: var e := InputEventScreenDrag.new(); e.index = i; e.position = p * get_window().content_scale_factor; Input.parse_input_event(e)
func tap(p: Vector2) -> void: toque(p, true); await s(.06); toque(p, false); await s(.06)
func pz(x: float, y: float) -> Vector2: var r: Rect2 = UI.pzT.get_global_rect(); return r.position + Vector2(x, y) * r.size / Vector2(Pz.atual().w, Pz.atual().h)
func puxa(a: Vector2, b: Vector2, t := .2, solta := true) -> void:
	toque(a, true); await s(.05); var n := maxi(3, int(t * 60))
	for k in n: arrasto(a.lerp(b, (k + 1.0) / n)); await get_tree().process_frame
	await s(.05)
	if solta: toque(b, false); await s(.05)
func tecla(k: int, on := true) -> void: var e := InputEventKey.new(); e.physical_keycode = k; e.pressed = on; Input.parse_input_event(e)
func anda(X: float) -> void:   # anda de verdade, com o dedo, ate a posicao
	var o := Vector2(UI.tam.x * .2, UI.tam.y * .7); toque(o, true); await get_tree().process_frame; var t := 0.0
	while absf(Luta.h.x - X) > 9 and t < 12: arrasto(o + Vector2(40 * signf(X - Luta.h.x), 0)); await get_tree().process_frame; t += get_process_delta_time()
	toque(o, false); await s(.45)
func fala() -> void:
	if Hist.lendo == "fala": await s(.3); await tap(UI.tam / 2)
func usa(n: String) -> void:
	for p in Hist.pts():
		if p.k == n:
			for i in 3 if Hist.lago() else 1: await anda(D.mX(p.X))   # no lago o ponto anda com a camera
			break
	if Hist.foco == null or Hist.foco.k != n: ok("chegar em " + n + " (foco %s x %.0f)" % [Hist.foco.k if Hist.foco else "-", Luta.h.x], false); return
	await get_tree().process_frame; await tap(UI.bAcao.get_global_rect().get_center()); await s(.1)
func limpaZ() -> void:
	for z in Luta.zs: z.B.queue_free(); z.S.queue_free()
	Luta.zs = []; Luta.h.hp = 6
