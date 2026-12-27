extends Node
## Tabelas do jogo: folhas de desenho dos corpos, medidas dos movimentos e imagens.
const F := 1.5      # o corpo e medido numa escala; a tela usa 1,5 ponto para cada uma
const OX := -93
const OY := -144
var hP: Array = []; var zP: Array = []      # recorte de cada desenho: x,y,w,h, posicao na folha, inicio dos dados
var hE: Array; var zE: Array                # onde ficam os olhos
var hL: PackedVector3Array; var zL: PackedVector3Array
var LN: Array; var AN: Array; var CN: Array; var MV: Dictionary; var ZN: Dictionary; var ZC: Array; var OMB: Array
var zmat: PackedByteArray
var cores := {}
var texs := {}
# o portugues no codigo e a chave; cada lingua e um arquivo dados/lingua_XX.json (portugues: traducao).
# lingua nova = o arquivo + o codigo dela aqui. O que faltar nela sai em ingles
const LINGUAS := ["en", "pt"]
var lingua := "en"

func _init() -> void:
	var j: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://dados/corpos.json"))
	for q in j.hP: hP.append(PackedInt32Array(q))
	for q in j.zP: zP.append(PackedInt32Array(q))
	hE = j.hE; zE = j.zE; LN = j.LN; AN = j.AN; CN = j.CN; MV = j.MV; ZC = j.ZC; OMB = j.OMB
	for l in j.hL: hL.append(Vector3(l[0], l[1], l[2]))
	for l in j.zL: zL.append(Vector3(l[0], l[1], l[2]))
	for k in MV:
		MV[k].i = int(MV[k].i); MV[k].n = int(MV[k].n)
	for k in j.ZN: ZN[k] = [int(j.ZN[k][0]), int(j.ZN[k][1])]
	for l in LINGUAS:
		var o: Dictionary = JSON.parse_string(FileAccess.get_file_as_string("res://dados/lingua_%s.json" % (l if l != "pt" else "en"))); var T := Translation.new(); T.locale = l
		for q in o: T.add_message(q, q if l == "pt" else o[q])
		TranslationServer.add_translation(T)
	fala(lingua)
	zmat = FileAccess.get_file_as_bytes("res://dados/zumbi.bin")

func fala(l: String) -> void: lingua = l if l in LINGUAS else "en"; TranslationServer.set_locale(lingua)
## traduz. Texto inteiro posto num Label ja se traduz sozinho; so o que e montado em pedacos precisa disto
func t(s: String) -> String: return TranslationServer.translate(s)

func cor(s: String) -> Color:
	var c = cores.get(s)
	if c == null:
		c = Color(s); cores[s] = c
	return c

func tex(n: String) -> Texture2D:
	var t = texs.get(n)
	if t == null:
		t = load("res://arte/%s.png" % n); texs[n] = t
	return t

func mX(X: float) -> float: return 235.0 + (X - 4.7) * 41.0
func kX(x: float) -> float: return 4.7 + (x / 1.5 - 235.0) / 41.0
func R(a: float, b: float) -> float: return randf_range(a, b)
func ap(v: float, a: float, p: float) -> float: return move_toward(v, a, p)
func sinal(v: float) -> int: return 1 if v > 0 else (-1 if v < 0 else 0)
var simulado := false      # testes rodam acelerados e usam o relogio do jogo
var relogio := 0.0
func _process(dt: float) -> void: relogio += dt * 1000
func agora() -> float: return relogio if simulado else Time.get_ticks_usec() / 1000.0
