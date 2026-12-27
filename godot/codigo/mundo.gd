extends Node
## Tudo que aparece no comodo: pintura com micropixel, lanterna, corpos, sangue, chuva, camera.
const VD := [[200, 37, 30, 23], [234, 37, 29, 23], [200, 64, 30, 40], [234, 64, 29, 40]]
const PISCA := [0, 1, 1, 2, 1, 2, 2, 1, 0, 1, 2, 1, 1, 0, 1, 2]
const PAD := {m = {tam = 1.0, qtd = 100.0, shq = 0.0, lin = 4.0, shg = 100.0}, s = {shq = 100.0, lin = 8.0, shg = 0.0}, g = {tam = 1.0, esp = 1.0, forte = 100.0}, l = {tam = 1.0, qtd = 100.0, shq = 0.0, lin = 4.0, shg = 100.0}}   # l: lago, mesmo filtro da cabana
var AJ := PAD.duplicate(true)
var MP := true; var GR := false
var vp := SubViewport.new(); var raiz := Node2D.new(); var cima := Node2D.new()
var fundo := Sprite2D.new(); var chao := Sprite2D.new(); var frente := Sprite2D.new(); var facho := Sprite2D.new(); var breu := Sprite2D.new()
var vida := Pincel.new(); var chuva := Pincel.new(); var alto := Pincel.new(); var luzes := Pincel.new()
var lago: Lago   # Lago Negro em folhas
var hB: Corpo; var hS: Corpo
var mF: ShaderMaterial; var mM: ShaderMaterial; var mB: ShaderMaterial
var K := 1; var DPR := 1.0; var cx := 0; var cy := 0; var cam = null; var t := 0.0; var dt := .016
var LZ := [0.0, 0.0, 1, 0.0]; var lanA := .1; var imgAtual := -1; var escurid := {}; var susto := 0.0
var manchas := {}; var pocas := {}; var chTex: ImageTexture; var chSujo := false
var ESC := []; var FU := []; var fuT := 0.0; var BAF := []; var bafT := 1.2; var VU := {q = 12.0, a = 0.0, on = false}
var ordem: Array = []
var lanterna := PointLight2D.new(); var clarao := PointLight2D.new(); var capsulas: Array = []; var nCap := 0

func mat(n: String) -> ShaderMaterial: var m := ShaderMaterial.new(); m.shader = load("res://luz/%s.gdshader" % n); return m
func bota(n: Node2D, z: int, em: Node = null) -> void: n.z_index = z; (em if em else cima).add_child(n)
func _ready() -> void:
	le(); vp.disable_3d = true; vp.gui_disable_input = true; vp.canvas_item_default_texture_filter = Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST; vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS; add_child(vp); vp.add_child(raiz); raiz.add_child(cima)
	mF = mat("fundo"); mM = mat("fundo"); mB = mat("breu")
	for m in [mF, mM, mB]: m.set_shader_parameter("azul", D.tex("azul"))
	mM.set_shader_parameter("usaMolde", 1.0); mM.set_shader_parameter("molde", D.tex("molde"))
	for s in [fundo, chao, frente, facho, breu]: s.centered = false
	fundo.material = mF; frente.material = mM; breu.material = mB; bota(fundo, 0, raiz); bota(vida, 1, raiz); bota(chao, 2); bota(chuva, 3); bota(facho, 1000); bota(alto, 1001); bota(breu, 1002); bota(luzes, 1003); cima.add_child(frente)
	# luzes da Godot: a lanterna e o clarao do tiro. So a pintura do comodo recebe; os corpos tem luz propria no shader
	var br := Image.create(8, 8, false, Image.FORMAT_RGBA8); br.fill(Color.WHITE); var bt := ImageTexture.create_from_image(br)
	for l in [lanterna, clarao]: l.texture = bt; l.shadow_enabled = true; l.shadow_filter = Light2D.SHADOW_FILTER_NONE; l.range_z_min = -4096; l.range_z_max = 4096; l.enabled = false; cima.add_child(l)
	lanterna.texture_scale = 90; clarao.texture_scale = 180; clarao.color = Color(1, .8, .5); lanterna.shadow_item_cull_mask = 1; clarao.shadow_item_cull_mask = 3
	for n in [chao, facho, breu, vida, chuva, alto, luzes]: n.light_mask = 0
	vida.f = desVida; chuva.f = desChuva; alto.f = desAlto; luzes.f = desLuzes
	hB = corpo("heroi", "heroi", D.hP); hS = sombra("heroi", D.hP); roupa(false)
	for i in 5: ESC.append({q = i % 4, x = 3.0 + i * 5, y = -i * 9.0, v = 0.0, e = float(i)})
	chTex = ImageTexture.create_from_image(Image.create(705, 318, false, Image.FORMAT_RGBA8)); chao.texture = chTex; ajusta()

# ---------- ajustes guardados
func le() -> void:
	if not FileAccess.file_exists("user://ajustes.json"): return
	var o = JSON.parse_string(FileAccess.get_file_as_string("user://ajustes.json"))
	if not (o is Dictionary): return
	MP = o.get("mp", true); GR = o.get("gr", false); Som.mudo = o.get("mudo", false); D.fala(o.get("lingua", "en")); var a: Dictionary = o.get("aj", {})
	for i in AJ:
		for j in AJ[i]:
			if a.has(i) and a[i].has(j): AJ[i][j] = float(a[i][j])
func guarda() -> void:
	var a := FileAccess.open("user://ajustes.json", FileAccess.WRITE)
	if a: a.store_string(JSON.stringify({mp = MP, gr = GR, mudo = Som.mudo, lingua = D.lingua, aj = AJ}))
func ajusta() -> void:
	var v: Dictionary = AJ.m if MP else AJ.s
	for m in [mF, mM, mB]:
		m.set_shader_parameter("mp", 1.0 if MP else 0.0); m.set_shader_parameter("tam", AJ.m.tam); m.set_shader_parameter("qtd", AJ.m.qtd / 100); m.set_shader_parameter("shq", v.shq / 100); m.set_shader_parameter("lin", v.lin); m.set_shader_parameter("shg", v.shg / 100)
	if lago: var q: Dictionary = AJ.l if MP else AJ.s; lago.ajusta(AJ.l.tam, AJ.l.qtd / 100, q.shq / 100, q.lin, q.shg / 100)
	mB.set_shader_parameter("mudou", 0.0 if v.lin == PAD.s.lin and v.shg == PAD.s.shg else 1.0)

# ---------- corpos
func corpo(n: String, pal: String, P: Array) -> Corpo:
	var c := Corpo.new(); c.tx = D.tex(n + "_a"); c.P = P; var m := mat("corpo"); m.set_shader_parameter("relevo", D.tex(n + "_n")); m.set_shader_parameter("paleta", D.tex("paleta_" + pal)); m.set_shader_parameter("lim", D.hL if n == "heroi" else D.zL); m.set_shader_parameter("fino", 1.0 if n == "heroi" else 0.0); c.material = m; c.light_mask = 0; c.tapa(2 if n == "heroi" else 1); cima.add_child(c); return c
func sombra(n: String, P: Array) -> Corpo: var c := Corpo.new(); c.tx = D.tex(n + "_a"); c.P = P; c.material = mat("sombra"); c.z_index = 4; c.light_mask = 0; cima.add_child(c); return c
func nasce(z) -> void: z.B = corpo("zumbi", "zumbi", D.zP); z.S = sombra("zumbi", D.zP)
func roupa(casa: bool) -> void:
	for c in [hB, hS]: c.tx = D.tex("heroi_b" if casa else "heroi_a"); c.queue_redraw()
	hB.material.set_shader_parameter("cores", D.tex("heroi_cb" if casa else "heroi_ca")); hB.material.set_shader_parameter("relevo", D.tex("heroi_nb" if casa else "heroi_n"))
func un(a: float, b: float, c: float, f: float, q: float) -> Array: var v := Vector3(a, b, c).normalized(); return [Vector4(v.x, v.y, v.z, f), q]
func fontes(x: float, y: float, d: int) -> Array:
	var C: Dictionary = Hist.CASA[Hist.k]; var o := [un(0, .55, .8, .34, 0)]; var X: float = C.ja[0] - x; var Z: float = -(y - C.ja[1] - 4) * 1.8; var n := sqrt(X * X + 676 + Z * Z); var k := 1.75 / (1 + (n / 120) ** 2)
	o.append(un(X / n * d, 26 / n + .12, Z / n + .30, k * .8, 0)); o.append(un((D.sinal(X) if X else 1) * d * .92, .30, -.30, minf(.95, k * .8), 0))
	if C.has("dj"):
		var B := y * 1.5; var u: float = x * 1.5 - (B - 171) * .95 - 4 - C.dj
		if u > 190 and u < 272 and B > 192 and B < 296: o.append(un(-.72 * d, .62, .30, 1.05, 0))
	if C.has("sempre") or Hist.luz:
		for l in C.lp:
			var a: float = l[0] - x; var b: float = l[2] + 10; var c: float = -(y - l[1]) * 1.8; var m := sqrt(a * a + b * b + c * c); var q: float = l[4] / (1 + (m / l[3]) ** 2)
			if q > .08: o.append(un(a / m * d, b / m, c / m + .45, q, 1))
	return o
func acende(B: Corpo, S: Corpo, q: int, x: float, y: float, d: int, q2: int, brilho: bool, porta: int) -> void:
	B.poe(q, q2); S.poe(q, q2); var P := Vector2(roundf(x * 1.5), roundf(y * 1.5)); B.position = P; B.scale.x = d; var X := roundf(x / 3) * 3; var Y := roundf(y / 2) * 2; var L := fontes(X, Y, d); var lan := 0.0 if B == hB else naLan(X, Y)
	if lan: L.append(un((1 if LZ[0] > X * 1.5 else -1) * d * .75, .25, .6, 1.15 * lan, .9))
	if Luta.clar > 0:
		var a: float = Luta.fogo.x / 1.5 - X; var n := absf(a) / 150
		if n < 1: L.append(un((D.sinal(a) if a else 1) * d * .8, .1, .5, 1.1 * (1 - n), 1))
	var A := PackedVector4Array(); var Q := PackedFloat32Array()
	for l in L.slice(0, 10): A.append(l[0]); Q.append(l[1])
	var m: ShaderMaterial = B.material; m.set_shader_parameter("nl", A.size()); A.resize(10); Q.resize(10); m.set_shader_parameter("luz", A); m.set_shader_parameter("quente", Q); m.set_shader_parameter("am", .13 + (.7 if brilho else 0.0)); m.set_shader_parameter("pos", P); m.set_shader_parameter("lado", float(d)); m.set_shader_parameter("porta", porta)
	var J: Array = Hist.CASA[Hist.k].ja; var dx: float = X - J[0]; var dy: float = (Y - J[1]) * 1.5; var n := sqrt(dx * dx + dy * dy); var fr := n < 300; n = maxf(n, 1)
	var sx := dx / n if fr else .25; var sy := .10 + .40 * maxf(0, dy / n) if fr else .12; var ex := Vector2(d, 0); var ey := Vector2(-sx * (.8 if fr else .3), -sy); S.transform = Transform2D(ex, ey, P)
	m = S.material; m.set_shader_parameter("pos", P); m.set_shader_parameter("ex", ex); m.set_shader_parameter("ey", ey); m.set_shader_parameter("porta", porta)

# ---------- capsulas: corpos da fisica da Godot. cada uma tem o proprio chao, na profundidade em que caiu
func capsula(p: Vector2, v: Vector2, piso: float, cart := false) -> void:
	nCap += 1; var cam_ := 1 << (nCap % 20 + 4); var b := RigidBody2D.new(); var c := CollisionShape2D.new(); var r := CapsuleShape2D.new(); r.radius = 1.0; r.height = 4.0; c.shape = r; b.add_child(c); b.position = p; b.linear_velocity = v; b.angular_velocity = D.R(-30, 30); b.gravity_scale = .42; b.collision_layer = cam_; b.collision_mask = cam_
	var m := PhysicsMaterial.new(); m.bounce = .48; m.friction = .5; b.physics_material_override = m; b.linear_damp = .3; b.angular_damp = 1.2; b.contact_monitor = true; b.max_contacts_reported = 1; var ch := StaticBody2D.new(); var cs := CollisionShape2D.new(); cs.shape = WorldBoundaryShape2D.new(); ch.add_child(cs); ch.position.y = piso; ch.collision_layer = cam_; ch.collision_mask = cam_; cima.add_child(ch); cima.add_child(b)
	b.body_entered.connect(func(_o):
		var f := absf(b.linear_velocity.y) + absf(b.linear_velocity.x) * .3
		if f > 14: Som.toca("capsula", clampf(f / 90, .15, 1), D.R(.94, 1.08)))
	capsulas.append({b = b, ch = ch, piso = piso, t = 0.0, cart = cart})
	if capsulas.size() > 18: tiraCap(capsulas.pop_front())
func tiraCap(c: Dictionary) -> void: c.b.queue_free(); c.ch.queue_free()
func chuta() -> void:
	for c in capsulas:
		c.t -= dt; var b: RigidBody2D = c.b; b.position.x = clampf(b.position.x, 44, 660)
		if c.t > 0 or b.position.y < c.piso - 6: continue
		for o in [Luta.h] + Luta.zs:
			var v: float = (o.ux * (170.0 if o.g > .5 else 85.0) if o.st == "cic" else 0.0) if o == Luta.h else o.vx * 1.5
			if absf(v) > 12 and absf(o.y * 1.5 - c.piso) < 9 and absf(o.x * 1.5 - b.position.x) < 9: c.t = .4; b.sleeping = false; b.apply_impulse(Vector2(v * D.R(.7, 1.2), -D.R(12, 45)) * b.mass, Vector2(D.R(-1, 1), D.R(-1, 1))); break
func luzGodot(kit: bool) -> void:
	lanterna.enabled = not kit; lanterna.position = Vector2(LZ[0], LZ[1]); clarao.enabled = Luta.clar > 0; clarao.position = Luta.fogo; clarao.energy = 1.7 if Luta.h.arma else 1.0
	for m in [mF, mM]: m.set_shader_parameter("canto", -raiz.position - cima.position)
	hB.sombreia(Vector2(6, -96), 7, true)
	for z in Luta.zs: var k: Array = D.ZC[z.B.q]; z.B.sombreia(Vector2(k[0] + D.OX, k[1] + D.OY), 8 * clampf(1.25 - absf(z.y - Luta.h.y) / 30, 0, 1), not Luta.noChao(z))

# ---------- lanterna
func medeLan(q: int, px: float, py: float) -> void:
	var h = Luta.h; var X: float; var Y: float; var A: float
	if h.m == "mira" or h.m == "tiro": var L := Luta.laser(); X = L.o.x; Y = L.o.y; A = atan2(L.p.y - L.o.y, maxf(1, absf(L.p.x - L.o.x)))
	else:
		var l = D.LN[q]
		if l is Array: X = px + h.d * (l[0] + D.OX); Y = py + l[1] + D.OY; A = atan(l[2] * .8) if Luta.atk >= 0 else atan(l[2] * .35) - .17
		else: X = h.x * 1.5 + h.d * 16; Y = h.y * 1.5 - 52; A = .5 if h.m == "morre" else -.05
	lanA += (A - lanA) * (1 - exp(-16 * dt)); LZ = [X, Y, h.d, roundf(lanA * 24) / 24]
func naLan(x: float, y: float) -> float:
	if Hist.k == "kit" or Hist.lago(): return 0
	var a: float = x * 1.5 - LZ[0]; var b: float = y * 1.5 - 62 - LZ[1]; var d := sqrt(a * a + b * b)
	if a * LZ[2] < 4 or d > 250: return 0
	return roundf(clampf(1.6 - absf(atan2(b, absf(a)) - LZ[3]) / .35, 0, 1) * maxf(0, 1.15 - d / 250) * 4) / 4

# ---------- chao: sangue que fica
func mancha() -> Image:
	if not manchas.has(Hist.k): manchas[Hist.k] = Image.create(705, 318, false, Image.FORMAT_RGBA8); pocas[Hist.k] = []
	return manchas[Hist.k]
func lava() -> void: manchas = {}; pocas = {}; chSujo = true
func faixa(c: Color, x: int, y: int, w: int) -> void:
	if y < 172 or y > 317: return
	var u := (y - 172) / 146.0; var a := maxi(x, ceili(84 - 55 * u)); var b := mini(x + w, int(621 + 54 * u))
	if b > a: mancha().fill_rect(Rect2i(a, y, b - a, 1), c); chSujo = true
func gota(x: float, y: float, s: int) -> void:
	var Y := roundi(minf(316, y)); var c := D.cor(Luta.CORJ[3 if randf() < .5 else 4]); var w := s + (randi() % 3 if s > 1 else 0)
	if Y > 206:
		faixa(c, roundi(x), Y, w)
		if s > 3: faixa(c, roundi(x), Y + 1, w)
func poca(x: float, y: float, rr: float) -> void: mancha(); pocas[Hist.k].append({x = x, y = y + 1, rr = rr, r = 4.0, p = 0, o = [D.R(0, 6), D.R(0, 6), D.R(0, 6)]})
func cresce() -> void:
	for p in pocas.get(Hist.k, []):
		if p.r >= p.rr: continue
		p.r = minf(p.rr, p.r + (p.rr * 1.15 - p.r) * 1.6 * dt)
		if int(p.r) == p.p: continue
		p.p = int(p.r); var a := maxi(2, int(p.r * .2))
		for j in range(-a, a + 1):
			var b := sqrt(1 - (j / (a + .6)) ** 2); var l := roundi(p.r * b * (.82 + .13 * sin(j * 1.3 + p.o[0]) + .1 * sin(j * .6 + p.o[2]))); var m := roundi(p.r * b * (.82 + .13 * sin(j * 1.3 + p.o[1]) + .1 * sin(j * .6 + p.o[2]))); var X := roundi(p.x); var Y := roundi(p.y + j)
			if Y > 316: continue
			faixa(D.cor("#21090b"), X - l, Y, l + m)
			if absi(j) < a and l + m > 10: faixa(D.cor("#360d10"), X - l + 4, Y, l + m - 8)
			if j == -(a >> 1) and m > 12: faixa(D.cor("#571a1b"), X - int(l * .45), Y, int(l * .5) + 3)

# ---------- troca de comodo
func troca(k: String) -> void:
	cam = null; imgAtual = -1; chSujo = true; frente.visible = k == "sala"; BAF.clear(); FU.clear(); capsulas.map(tiraCap); capsulas = []; var lag := k == "beira"; var kit := k == "kit" or lag
	if lag and lago == null: lago = Lago.new(); cima.add_child(lago); cima.move_child(lago, 0); ajusta()
	if lago: lago.liga(lag)
	fundo.visible = not lag
	if lag: k = "kit"
	for m in [mF, mM]: poeImg(m, "l", ["la", "lb", "lf"], k); m.set_shader_parameter("vl", D.tex("kit_v" if kit else k + "_vl")); m.set_shader_parameter("liso", .62 if kit or Hist.CASA[k].has("sempre") else .80)
	for m in [mF, mM, mB]: m.set_shader_parameter("lan", 0.0 if kit else 1.0)
	if not kit: breu.texture = D.tex(k + "_breu"); facho.texture = D.tex(k + "_facho")
	fundo.texture = D.tex("kit_v" if kit else k + "_vl"); frente.texture = fundo.texture
	if not kit and not escurid.has(k):
		var im: Image = breu.texture.get_image(); var L := PackedFloat32Array()
		for x in 705: L.append(im.get_pixel(x, 170).a)
		escurid[k] = L
func poeImg(m: ShaderMaterial, l: String, u: Array, k: String) -> void:
	if k == "kit": l = "s"
	for i in 3: m.set_shader_parameter(u[i], D.tex("%s_%s_%s" % [k, l, "abf"[i]]))
func pintura() -> void:
	var k: String = "kit" if Hist.lago() else Hist.k; var i := 0
	if k == "sala": i = PISCA[int(t * 2.5) % 16]
	elif Hist.luz and Hist.CASA[k].lp.size() and k != "kit": i = 1
	if i == imgAtual: return
	imgAtual = i; var l := str(i) if k == "sala" else "a" if i else "s"; poeImg(mF, l, ["ta", "tb", "tf"], k); mF.set_shader_parameter("va", D.tex("kit_v" if k == "kit" else "%s_v%s" % [k, l if k == "sala" else "a" if i else ""]))
	if k == "sala": poeImg(mM, "0", ["ta", "tb", "tf"], k); mM.set_shader_parameter("va", D.tex("sala_v0"))

# ---------- quadro
func naTela(p: Vector2) -> Vector2: return p * DPR / K + Vector2(cx, cy)
func desenha(d: float) -> void:
	dt = d; t += d; var h = Luta.h; var W := get_window().size; DPR = get_window().content_scale_factor
	K = maxi(1, mini(ceili(W.y / 318.0 - .04), maxi(1, W.x / 195))); var V := Vector2i(ceili(float(W.x) / K), ceili(float(W.y) / K))
	if vp.size != V: vp.size = V
	var a: float = (705 - V.x) / 2.0 if V.x > 665 else clampf(h.x * 1.5 - V.x / 2.0 + (clampf(h.ox * .42, -V.x * .36, V.x * .36) if h.m in ["mira", "tiro", "rec"] else 0.0), 20, 705 - V.x - 20)
	cam = a if cam == null else cam + (a - cam) * (1 - exp(-7.7 * dt)); cx = roundi(cam); cy = roundi((318 - V.y) * .5 if V.y >= 318 else clampf(h.y * 1.5 - V.y * .8, 0, 318 - V.y)); raiz.position = Vector2(-cx, -cy)
	cima.position = Vector2(roundf(sin(t * 91) * Luta.tremor * .5), roundf(cos(t * 77) * Luta.tremor * .35)) if Luta.tremor > .3 else Vector2.ZERO
	if Hist.lago():
		lago.quadro(dt, cx, cy + V.y)
		for p in Hist.pts(): var u: Vector2 = p.w; p.X = 4.7 + (u.x / 1.5 - 235.0) / 41.0; p.py = u.y
	pintura(); var q := Luta.pose(); var kit: bool = Hist.k == "kit" or Hist.lago(); medeLan(q, roundf(h.x * 1.5), roundf(h.y * 1.5)); var lz := Vector4(LZ[0], LZ[1], LZ[2], LZ[3])
	for m in [mF, mM, mB]: m.set_shader_parameter("lz", lz)
	acende(hB, hS, q, h.x, h.y, h.d, D.MV.andam.i + int(h.fm * 24) % 24 if h.anda2 and h.m in ["mira", "tiro"] else -1, false, 0)
	hB.visible = not (h.inv > 0 and h.m != "dano" and h.m != "morre" and int(t * 14) % 2)
	ordem.clear(); ordem.append([h.y * 1.5, hB])
	for z in Luta.zs: acende(z.B, z.S, Luta.qz(z), z.x, z.y, z.d, -1, z.fl > 0, z.ent); z.B.position.y -= roundf(z.alt * 1.5); ordem.append([z.y * 1.5 - (6 if z.a == "die" else 0), z.B])
	if frente.visible: ordem.append([232.0, frente])
	ordem.sort_custom(func(A, B): return A[0] < B[0])
	for i in ordem.size(): ordem[i][1].z_index = 10 + i
	luzGodot(kit); chuta(); cresce()
	if chSujo: chSujo = false; chTex.update(mancha())
	# medo: apagao, vulto na janela
	var fa: float = Luta.falha; Luta.falha = maxf(0, fa - dt); susto = 0.0
	if fa > 0: susto = (int(fa * 22) % 2 * .5 + .25) if fa > 1.55 else .74 if fa > .55 else (.3 if int(fa * 17) % 3 else .62)
	if not kit: vulto()
	else: VU.a = 0.0
	facho.visible = not MP and not kit; facho.modulate.a = (.90 + .10 * sin(t * .35)) * clampf(AJ.s.shq / 100, 0, 1); breu.visible = not kit and (not MP or susto > 0 and Luta.clar <= 0); mB.set_shader_parameter("susto", susto if Luta.clar <= 0 else 0.0); mB.set_shader_parameter("dono", Vector2(h.x, h.y) * 1.5)
	mB.set_shader_parameter("forcaB", (.12 if Luta.clar > 0 else .93 + .07 * sin(t * 1.3)) * ((.22 if Hist.k == "porao" else .45) if Hist.luz and Hist.CASA[Hist.k].lp.size() and not Hist.CASA[Hist.k].has("sempre") else 1.0))
	for p in [vida, chuva, alto, luzes]: p.queue_redraw()
func vulto() -> void:
	VU.q -= dt; var C: Dictionary = Hist.CASA[Hist.k]; var perto: bool = not C.has("dj") or absf(Luta.h.x - 160 - C.get("dj", 0) / 1.5) < 58 or Luta.falha > .2 or Luta.clar > 0
	if not VU.on and VU.q < 0 and not perto: VU.on = true; VU.q = 5 + randf() * 5
	if VU.on and (perto or VU.q < 0): VU.on = false; VU.q = 14 + randf() * 20
	VU.a = minf(1, VU.a + dt * .5) if VU.on else 0.0 if perto else maxf(0, VU.a - dt * .6)
func desVida(g: Node2D) -> void:
	if Hist.k == "kit":
		var c := int(t * 1.3); var v := c * 37 % 11 / 11.0; var k: Color = [Color8(20, 40, 70), Color8(210, 225, 235), Color8(120, 90, 60)][c * 7 % 3]; k.a = .10 + .22 * v; g.draw_rect(Rect2(358, 139, 30, 26), k); g.draw_rect(Rect2(358, 139 + int(t * 22) % 26, 30, 1), Color(.86, .92, .94, .25)); fuT -= dt
		if fuT < 0: fuT = .22; FU.append({n = 0.0, f = randf() * 6})
		for p in FU: p.n += dt; var s := 2 if p.n > 1.8 else 1; g.draw_rect(Rect2(roundf(229 + sin(p.n * 1.7 + p.f) * (1 + p.n * 1.6)), roundf(179 - p.n * 13), s, s), Color(.745, .745, .72, roundf(.34 * maxf(0, 1 - p.n / 3.4) * 12) / 12))
		FU = FU.filter(func(p): return p.n < 3.4)
const SETA := ["##########", "#oooooooo#", "#oooooooo#", ".#oooooo#.", "..#oooo#..", "...#oo#...", "....##...."]
const CHECK := ["......##", ".....#o#", "##..#oo#", "#o##oo#.", "#oooo#..", ".#oo#...", "..##...."]
const LUPA := ["..###..", ".#ooo#.", "#oo.oo#", "#o...o#", "#oo.oo#", ".#ooo#.", "..###.."]
const LADO := ["##.....", "#o##...", "#ooo##.", "#ooooo#", "#ooooo#", "#ooo##.", "#o##...", "##....."]
func figura(g: Node2D, L: Array, x: float, y: float, cor: Color, vira := false) -> void:   # x: meio, y: base
	var X: float = roundf(x) - (L[0].length() >> 1); var Y: float = roundf(y) - L.size(); var n: int = L[0].length()
	for j in L.size():
		for i in n:
			var c: String = L[j][n - 1 - i if vira else i]
			if c != ".": g.draw_rect(Rect2(X + i, Y + j, 1, 1), Color(D.cor("#0b0c0e"), cor.a) if c == "#" else cor)
func marcas(g: Node2D) -> void:
	if Hist.lendo != "" or Hist.tr != null: return
	var al: Dictionary = Hist.alvo(); var h = Luta.h; var bx := roundf(absf(sin(t * 3.4)) * 4)
	for p in Hist.pts():
		var X: float = roundf(D.mX(p.X) * 1.5); var Y: float = p.py - 5; var on: bool = Hist.foco != null and Hist.foco.k == p.k; var eh: bool = al.get("k", "") == p.k
		if lago and lago.visible: lago.contorno(p.k, Color("#ffd76a", .55 + .45 * sin(t * 5)) if eh else Color("#f4ead0", .9) if on else Color(1, 1, 1, 0))
		if eh:   # proximo passo: seta grande pulando
			figura(g, SETA, X, Y - bx, D.cor("#ffcf4a")); var u := fmod(t * .9, 1.0)
			if not Hist.lago(): var r := roundf(4 + u * 9); g.draw_rect(Rect2(X - r, Y + 5 - roundf(r * .5), r * 2, roundf(r)), Color(1, .81, .29, (1 - u) * .8), false, 1)
		elif Hist.visto(p): figura(g, CHECK, X, Y, D.cor("#b6c7b4" if on else "#8fa293"))   # ja visto
		elif on: figura(g, SETA, X, Y - bx * .5, D.cor("#e9e2cc"))
		else: figura(g, LUPA, X, Y - roundf(sin(t * 2.2 + X) * 1.2), Color(D.cor("#d9cfae"), .8))   # da para examinar
	# alvo fora da tela ou em outro comodo: seta na borda
	var V := vp.size; var d: int = al.get("lado", 0)
	if al.has("k"):
		for p in Hist.pts():
			if p.k == al.k: var X: float = D.mX(p.X) * 1.5; d = -1 if X < cx + 6 else 1 if X > cx + V.x - 6 else 0
	if d: figura(g, LADO, (cx + V.x - 12 if d > 0 else cx + 12) + d * bx, h.y * 1.5 - 50, D.cor("#ffcf4a"), d < 0)
func recorta(g: Node2D, r: Rect2, L: Array, dj: float, c: Color) -> void:
	for v in L:
		var i := r.intersection(Rect2(v[0], v[1], v[2], v[3]))
		if i.has_area(): i.position.x += dj; g.draw_rect(i, c)
func desChuva(g: Node2D) -> void:
	var C: Dictionary = Hist.CASA[Hist.k]
	if not C.has("dj"): return
	for i in 22: var s := t * (2.1 + i % 3 * .4) + i * .37; var n := floorf(s); s -= n; recorta(g, Rect2(roundf(198 + fmod(i * 37.7 + n * 13, 68) - s * 3), roundf(34 + s * 76), 1, 5), VD, C.dj, Color(.77, .81, .816, .26))
	for e in ESC:
		var v: Array = VD[e.q]; e.e -= dt
		if e.e < 0: e.e = .12 + randf() * .9; e.v = 0.0 if randf() < .35 else 8 + randf() * 34
		e.y += e.v * dt
		if e.y > v[3]: e.q = randi() % 4; v = VD[e.q]; e.x = 2 + randf() * (v[2] - 4); e.y = -4.0
		var X := roundf(v[0] + e.x); var Y := roundf(v[1] + e.y); recorta(g, Rect2(X, Y - 9, 1, 9), VD, C.dj, Color(.27, .31, .33, .35)); recorta(g, Rect2(X, Y, 1, 2), VD, C.dj, Color(.816, .847, .85, .8))
func desAlto(g: Node2D) -> void:
	var h = Luta.h; var kit: bool = Hist.k == "kit"
	if not kit:   # bafo no frio
		bafT -= dt
		if bafT < 0 and h.m != "morre":
			bafT = 1.15 if h.st == "cic" and h.g > .5 else 2.9; var o: Array = D.hE[hB.q]
			for i in 16: BAF.append({x = roundf(h.x * 1.5) + h.d * (o[0] + D.OX + 4.0), y = roundf(h.y * 1.5) + o[1] + D.OY + 8 + randf() * 2, v = h.d * (10 + randf() * 24), w = -(1 + randf() * 7), e = i * .035, n = 0.0, s = randf() * 3})
		for p in BAF:
			p.e -= dt
			if p.e > 0: continue
			p.n += dt; p.v *= 1 - 1.6 * dt; p.x += p.v * dt; p.y += p.w * dt; var s := 1 + int(p.n * 2 + p.s * .5); var c := Color(.737, .79, .81, roundf(maxf(0, .20 * (1 - p.n / 1.25) * minf(1, p.n * 8)) * 16) / 16); var X := roundf(p.x - s / 2.0); var Y := roundf(p.y - s / 2.0)
			if s < 3: g.draw_rect(Rect2(X, Y, s, s), c)
			else: g.draw_rect(Rect2(X + 1, Y, s - 2, s), c); g.draw_rect(Rect2(X, Y + 1, 1, s - 2), c); g.draw_rect(Rect2(X + s - 1, Y + 1, 1, s - 2), c)
		BAF = BAF.filter(func(p): return p.n < 1.25)
	var dj: float = Hist.CASA[Hist.k].get("dj", 0)
	if VU.a > .02: g.draw_texture(D.tex("vulto"), Vector2(190 + dj, 30), Color(1, 1, 1, roundf(VU.a * 5) / 5 * .92))
	if not MP and Hist.CASA[Hist.k].has("dj"):
		for i in 18: var s := fmod(i * .618 + t * (.006 + .004 * (i % 3)), 1); var u := fmod(i * .377, 1); var Y := 66 + fmod(i * .271, 1) * 34; var Q := 209 + (103 - Y) / 66 * 77; g.draw_rect(Rect2(roundf(203 + u * 56 + ((Q - 171) * .95 + 4) * s + 3 * sin(t * .3 + i * 2)) + dj, roundf(Y + (Q - Y) * s + 2 * sin(t * .23 + i)), 1, 1), Color(.77, .816, .83, .42 * sin(PI * s) * (.6 + .4 * sin(t * .7 + i * 1.7))))
func fio(g: Node2D, a: Vector2, b: Vector2, de: int, c: Color) -> void:
	var T := Traco.new(); T.g = g; var n := maxf(absf(b.x - a.x), absf(b.y - a.y))
	if n > de: var i := a.lerp(b, de / n); T.reta(c, i.x, i.y, b.x, b.y)
func desLuzes(g: Node2D) -> void:
	marcas(g)
	var h = Luta.h; var E: PackedFloat32Array = escurid.get(Hist.k, PackedFloat32Array())
	if Hist.k != "kit" and Luta.clar <= 0:   # olhos no escuro
		for z in Luta.zs:
			if z.a == "die" or fmod(t * .8 + z.fase * 9, 4) < .12: continue
			var k := 0.0 if naLan(z.x, z.y) > .3 else maxf(susto * 1.1, maxf(0, (E[clampi(int(z.x * 1.5), 0, 704)] - .35) / .5) if E.size() else 0.0)
			if k <= .15: continue
			var o: Array = D.zE[z.B.q]; var X := roundf(roundf(z.x * 1.5) + z.d * (o[0] + D.OX))
			if z.ent and (X > 650 or X < 55): continue
			g.draw_rect(Rect2(X, roundf(z.y * 1.5 + o[1] + D.OY), 2, 1), Color(.81, .86, .8, minf(1, k * .95)))
	for c in capsulas:   # deitada ou em pe, conforme a fisica
		var u := Vector2.UP.rotated(c.b.rotation); var P: Vector2 = c.b.position.round(); var de := absf(u.x) > absf(u.y); g.draw_rect(Rect2(P - (Vector2(2, 1) if de else Vector2(1, 2)), Vector2(3, 2) if de else Vector2(2, 3)), D.cor("#8c2620" if c.cart else "#b88a3e")); g.draw_rect(Rect2(P - (Vector2(2, 1) if de else Vector2(1, 2)), Vector2.ONE), D.cor("#f0cf86"))
	for p in Luta.part: g.draw_rect(Rect2(roundf(p.x), roundf(p.y - p.z), p.s, p.s), p.c)
	if h.m == "mira" or h.m == "tiro": var A := Luta.laser(); var b: Vector2 = A.p.round(); fio(g, A.o, A.p, 2, Color(1, .184, .133, .5)); g.draw_rect(Rect2(b - Vector2.ONE, Vector2(3, 3)), D.cor("#ff2f22")); g.draw_rect(Rect2(b, Vector2.ONE), D.cor("#ffd0b8"))
	if h.risco != null:
		var A: Dictionary = h.risco
		if Luta.clar > 0 and not A.has("fios"): var c: Vector2 = A.c.round(); var d: int = h.d; g.draw_rect(Rect2(c.x if d > 0 else c.x - 9, c.y - 1, 9, 3), D.cor("#ffb347")); g.draw_rect(Rect2(c.x + (2 if d > 0 else -4), c.y - 4, 3, 9), D.cor("#ffb347")); g.draw_rect(Rect2(c.x if d > 0 else c.x - 5, c.y - 1, 5, 3), D.cor("#fff3c4"))
		if A.has("fios"):
			A.c = A.o
			for p in A.fios: fio(g, A.c, p, 10, Color(1, .886, .627, .55))
			if Luta.clar > 0:   # labareda da escopeta
				var o: Vector2 = A.c; var e: Vector2 = (A.p - A.c).normalized(); var lado := e.orthogonal()
				for q in [[30.0, 9.0, "#c8541e"], [22.0, 7.0, "#ffb347"], [13.0, 4.0, "#fff3c4"]]:
					for a in int(q[0]): var w: float = q[1] * sin(PI * minf(1, (a + 3) / q[0])) * (1.0 if a % 3 else .7); g.draw_rect(Rect2((o + e * a - lado * w).round(), Vector2.ONE * 2), D.cor(q[2])); for b in int(w * 2): g.draw_rect(Rect2((o + e * a + lado * (b - w)).round(), Vector2.ONE * 2), D.cor(q[2]))
		else: fio(g, A.o, A.p, 14, Color(1, .886, .627, .8))
	if Hist.fim and Hist.k == "sala" and Hist.lendo == "":
		for i in 7: g.draw_rect(Rect2(roundf(D.mX(3.1) * 1.5) - 6 + i, 296 + roundf(sin(t * 4) * 3) + i, 13 - 2 * i, 1), D.cor("#e2c27a"))
