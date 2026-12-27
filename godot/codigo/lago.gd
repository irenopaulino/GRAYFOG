class_name Lago extends Node2D
## Lago Negro: cena 3D com luz de verdade, passada no filtro de pixel. A Godot mexe a agua e cuida da colisao.
const Y0 := 115   # quanto a imagem sobra em cima (celular em pe)
# onde nao da para pisar, em pontos da tela: carro, margem, corpo e bolsa, marcador
const BARRA := [[-20, 100, 326, 236], [326, 100, 725, 232], [394, 216, 518, 251], [522, 216, 560, 250]]
const CONT := {lg_corpo = "corpo", lg_bolsa = "bolsa", lg_sapato = "sapato", lg_agua = "deck", lg_carro = "carro"}
var cap := Sprite2D.new(); var ar := Ar.new(); var arF := Ar.new(true); var co := {}; var t := 0.0; var ag := ShaderMaterial.new(); var forma := RectangleShape2D.new()

func _ready() -> void:
	var s := Sprite2D.new(); s.texture = load("res://lago/lago.png"); s.centered = false; s.position.y = -Y0; s.light_mask = 0; ag.shader = load("res://luz/agua.gdshader"); ag.set_shader_parameter("linha", 122.0 + Y0); ag.set_shader_parameter("mascara", load("res://lago/mascara.png")); s.material = ag; add_child(s)
	ag.set_shader_parameter("tb", load("res://lago/lago_b.png")); ag.set_shader_parameter("tf", load("res://lago/lago_f.png")); ag.set_shader_parameter("azul", D.tex("azul"))
	for n in CONT: var c := Sprite2D.new(); c.texture = load("res://lago/c_%s.png" % CONT[n]); c.centered = false; c.position.y = -Y0; c.light_mask = 0; c.modulate.a = 0; add_child(c); co[n] = c
	cap.texture = load("res://lago/frente.png"); cap.centered = false; cap.light_mask = 0; cap.z_index = 60; cap.z_as_relative = false; add_child(cap); add_child(ar); arF.z_index = 40; arF.z_as_relative = false; add_child(arF)
	forma.size = Vector2(16, 4)
	for b in BARRA: var c := StaticBody2D.new(); var k := CollisionShape2D.new(); var r := RectangleShape2D.new(); r.size = Vector2(b[2] - b[0], b[3] - b[1]); k.shape = r; c.add_child(k); c.position = Vector2(b[0] + b[2], b[1] + b[3]) / 2; c.collision_layer = 2; c.collision_mask = 0; add_child(c)
func contorno(n: String, c: Color) -> void: co[n].modulate = c
func ajusta(tam: float, qtd: float, shq: float, lin: float, shg: float) -> void:
	for q in [["tam", tam], ["qtd", qtd], ["shq", shq], ["lin", lin], ["shg", shg]]: ag.set_shader_parameter(q[0], q[1])
func liga(on: bool) -> void: visible = on
func quadro(dt: float, cx: float, baixo: float) -> void:
	cap.position = Vector2(roundf(-60 - (cx - 200) * .35), baixo - 118)   # capim colado embaixo da tela, anda mais que o fundo
	t += dt; ag.set_shader_parameter("passo", floorf(t * 5)); ar.anda(dt); arF.anda(dt)
## colisao da Godot: os pes dele cabem ali?
func cabe(px: float, py: float) -> bool:
	var q := PhysicsShapeQueryParameters2D.new(); q.shape = forma; q.transform = global_transform * Transform2D(0, Vector2(px, py)); q.collision_mask = 2; return get_world_2d().direct_space_state.intersect_shape(q, 1).is_empty()
