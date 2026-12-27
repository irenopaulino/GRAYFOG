class_name Corpo extends Node2D
## Um corpo (ou a sombra dele) recortado da folha. q: desenho; q2: pernas que andam enquanto o tronco mira
var tx: Texture2D
var P: Array
var q := -1
var q2 := -1
func poe(a: int, b := -1) -> void:
	if a == q and b == q2: return
	q = a; q2 = b; queue_redraw()
func parte(i: int, c: float, dx := 0, dy := 0) -> void:
	var b: PackedInt32Array = P[i]; draw_texture_rect_region(tx, Rect2(b[0] + D.OX + dx, b[1] + D.OY + dy, b[2], b[3]), Rect2(b[4], b[5], b[2], b[3]), Color(c, 1, 1))
func _draw() -> void:
	if q < 0: return
	if q2 < 0: return parte(q, 0)
	var a: Array = D.AN[q2 - D.MV.andam.i]; parte(q2, .5); parte(q, 1, int(a[0]), int(a[1]))

## silhueta que barra as luzes da Godot
var oc: LightOccluder2D
func tapa(mascara: int) -> void: oc = LightOccluder2D.new(); oc.occluder = OccluderPolygon2D.new(); oc.occluder_light_mask = mascara; add_child(oc)
func sombreia(cab: Vector2, larg: float, on: bool) -> void:
	oc.visible = on and larg > .5 and visible
	if oc.visible: oc.occluder.polygon = PackedVector2Array([cab + Vector2(-larg * .7, -8), cab + Vector2(larg * .7, -8), cab + Vector2(larg, 18), Vector2(larg * .8, -4), Vector2(-larg * .8, -4), cab + Vector2(-larg, 18)])
