extends Node
## Efeitos (wav) e trilha em pistas separadas, que sobem e descem conforme a cena.
var vol := {}                 # volume original de cada som
var ondas := {}
var toc: Array[AudioStreamPlayer] = []
var it := 0
var ligado := false
var mudo := false
var P := {}                   # pistas em laco
var G := {}                   # volume atual de cada pista
var frit := 0.0
var fritT := 0.0
var chuvaAlvo := .11
var chuvaV := .11
var amb := [4.0, 14.0, 20.0, 1.0]
var tique := false
var arT := .5
const LACO := {"M_pi": .357, "M_por": .357, "M_co": .357, "M_dr": .357, "M_te": .357, "L_casa": .125, "L_chuva": .125, "L_fritura": .125}

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	vol = JSON.parse_string(FileAccess.get_file_as_string("res://som/volumes.json"))
	if not OS.has_feature("web"):
		var l := AudioEffectHardLimiter.new(); l.ceiling_db = -2.0; AudioServer.add_bus_effect(0, l)
	for i in 28:
		var p := AudioStreamPlayer.new(); add_child(p); toc.append(p)
	for n in vol:
		var b: String = n
		var u := b.rfind("_")
		if u > 0 and b.substr(u + 1).is_valid_int(): b = b.substr(0, u)
		if not ondas.has(b): ondas[b] = []
		ondas[b].append(n)

func liga() -> void:
	if ligado: return
	ligado = true
	for n in LACO:
		var s: AudioStreamOggVorbis = load("res://som/%s.ogg" % n); s.loop = true
		var p := AudioStreamPlayer.new(); p.stream = s; p.volume_db = -80
		# na web a trilha toca em fluxo, para nao encher a memoria do celular
		if OS.has_feature("web"): p.playback_type = AudioServer.PLAYBACK_TYPE_STREAM
		add_child(p); P[n] = p; G[n] = 0.0; p.play()

func muda(v: bool) -> void:
	mudo = v; AudioServer.set_bus_mute(0, v)
	for p in toc:
		if v: p.stop()

func toca(n: String, v := 1.0, tom := 1.0, atraso := 0.0) -> void:
	if not ligado or mudo or not ondas.has(n): return
	if atraso > 0:
		await get_tree().create_timer(atraso).timeout
	var L: Array = ondas[n]
	var f: String = L[randi() % L.size()]
	var p := toc[it]; it = (it + 1) % toc.size()
	p.stream = load("res://som/%s.wav" % f)
	p.volume_db = linear_to_db(maxf(.0001, float(vol[f]) * v / .9 * .8)); p.pitch_scale = tom
	p.play()

func passo() -> void:
	var h = Luta.h
	var k: String = Hist.k
	if k == "porao": return toca("passo_por", D.R(.8, 1.2))
	var t: bool = k == "sala" and h.x > 140 and h.x < 280 and h.y > 172 or k == "corredor" and h.x > 100 and h.x < 370 and h.y > 158 and h.y < 176 or k == "quarto" and h.y > 158 and h.x > 170 and h.x < 300 or k == "escritorio" and h.y > 158 and h.x > 150 and h.x < 310 or k == "kit" and h.x > 90 and h.x < 260 and h.y > 160
	toca("passo_tap" if t else "passo_mad", D.R(.8, 1.2))
func gemido(v: float) -> void: toca("gemido", v / .35, D.R(.94, 1.06))
func arrasta(v: float) -> void: toca("arrasta", v)
func dente(n: int) -> void: toca("dente%d" % clampi(n / 2, 0, 4))
func risco(p: float) -> void: toca("risco%d" % clampi(roundi(p * 4), 0, 4))
func bateOvo(v: float) -> void: toca("bateovo%d" % clampi(roundi(minf(1, v / 500) * 4), 0, 4))
func sinal(e: float, c: float) -> void:
	if e < 1: toca("sinalT%d" % clampi(roundi(c * 7), 0, 7))
	else: toca("sinalR", minf(.10, .02 + e * .008) / .10)
var cq := 0
func chiaR() -> void:
	cq += 1
	if cq % 5 == 0: toca("chiaR")
func fritura(f: float) -> void: frit = .02 + .07 * f; fritT = .25
func raspa() -> void:
	if randf() < .12: toca("raspa")
func apaga() -> void: toca("apaga")
func chuvaDaAbertura() -> void: chuvaV = .004; chuvaAlvo = .13

func _process(dt: float) -> void:
	if not ligado: return
	var luta: bool = Luta.vivos() > 0 and Hist.lendo == "" and Luta.h.m != "morre"
	var pz: bool = Hist.lendo == "pz"
	var por: bool = Hist.k == "porao" and not Hist.luz
	var fim1: bool = Hist.fim == 1
	var pi := .12 if luta else .5 if pz else .35 if por else .85
	var A := {"M_pi": [0.0 if por else pi, .5], "M_por": [pi if por else 0.0, .5], "M_co": [.35 if luta else .45 if pz else .8, .8], "M_dr": [.7 if luta else 1.15 if por else .85, 1.0],
		"M_te": [.9 if luta or fim1 and Hist.lendo == "" else 0.0, .18 if luta else .9], "L_casa": [1.0, .3], "L_chuva": [chuvaV / .11, .1], "L_fritura": [frit / .09, .05]}
	chuvaV = move_toward(chuvaV, chuvaAlvo, dt * .014)
	fritT -= dt
	if fritT < 0: frit = 0.0
	for n in A:
		var g: float = G[n]
		g += (A[n][0] - g) * (1 - exp(-dt / A[n][1])); G[n] = g
		P[n].volume_db = linear_to_db(maxf(.00001, 0.0 if mudo else g * LACO[n] * .8))
	# a casa: madeira que estala, vento, relogio
	for i in 4:
		amb[i] -= dt
		if amb[i] > 0: continue
		if i == 0: amb[i] = D.R(2.5, 7); toca("estalo")
		elif i == 1: amb[i] = D.R(9, 22); toca("range")
		elif i == 2: amb[i] = D.R(14, 30); toca("vento")
		else:
			amb[i] = 1.0; tique = not tique
			if Hist.k == "sala" and Hist.tem("chaveA"): toca("tic" if tique else "tac")
	if Hist.lendo != "" and not Hist.solto(): return
	arT -= dt
	if arT < 0:
		arT = D.R(.42, .62)
		var L: Array = Luta.zs.filter(func(z): return z.a == "walk" and absf(z.vx) > 6)
		if L.size():
			var z = L[randi() % L.size()]; arrasta(maxf(.15, 1 - absf(z.x - Luta.h.x) / 330))
