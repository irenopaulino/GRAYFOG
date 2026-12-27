extends CanvasLayer
## Botoes, textos, telas por cima do jogo e toda a entrada (dedo, mouse, teclado).
const VERSAO := "versão 79 · Godot"
const DES := {sai = ["x.....x", ".x...x.", "..x.x..", "...x...", "..x.x..", ".x...x.", "x.....x"], volta = ["..xxx..", ".x...x.", "x....x.", "x..xxxx", "x...xx.", ".x...x.", "..xxx.."], foto = ["xxxxxxx", "x.....x", "x..x..x", "x.xxx.x", "xxxxxxx", "x.....x", "xxxxxxx"], eng = ["..x.x..", ".xxxxx.", "xxx.xxx", ".x...x.", "xxx.xxx", ".xxxxx.", "..x.x.."], chave = [".xx....", "x..x...", "x..xxxx", ".xx..x.", ".......", ".......", "......."], gazua = ["x......", ".x.....", "..x....", "...x...", "....x..", "....xx.", "......x"], meia = ["xxxx...", "x..x...", "x.x....", "x..x...", "x.x....", "xxxx...", "......."], som = ["...x..x", "..xx.x.", "xxxx.x.", "xxxx.x.", "xxxx.x.", "..xx.x.", "...x..x"], mudo = ["...x...", "..xx.x.x", "xxxx..x", "xxxx..x", "xxxx.x.x", "..xx...", "...x..."]}
const BAR := [["m", "tam", "Pixel: tamanho", 1, 5, .5], ["m", "qtd", "Pixel: quantidade", 0, 100, 5], ["*", "shq", "Shader: quantidade", 0, 100, 5], ["*", "lin", "Shader: linhas", 1, 16, 1], ["*", "shg", "Shader: gradiente", 0, 100, 5], ["g", "tam", "Grão: tamanho", .5, 5, .25], ["g", "esp", "Grão: espaçamento", 1, 10, .5], ["g", "forte", "Grão: força", 10, 300, 10]]

class Botao extends PanelContainer:
	var fn: Callable; var noAperto := false; var l := Label.new(); var ligado := false; var ouro := false; var ic: TextureRect
	func _init(s: String, f: Callable, tam := 14, alt := 44) -> void:
		fn = f; l.text = s; l.label_settings = UI.letra(tam, "#d8d4c4", true); l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER; custom_minimum_size.y = alt; add_child(l); mouse_filter = MOUSE_FILTER_IGNORE; UI.botoes.append(self); pinta()
	func icone(n: String) -> void:
		if ic == null: l.visible = false; ic = TextureRect.new(); ic.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; ic.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; ic.custom_minimum_size = Vector2(24, 21); ic.size_flags_vertical = SIZE_SHRINK_CENTER; ic.size_flags_horizontal = SIZE_SHRINK_CENTER; add_child(ic); custom_minimum_size.x = 58
		ic.texture = UI.icone(n); if_icone(ligado)
	func pinta() -> void: var on := ligado or ouro; add_theme_stylebox_override("panel", UI.caixa("#d8c79a" if on else "#17191ee6", "#d8c79a" if on else "#3a4148", 10)); l.label_settings.font_color = D.cor("#17130e" if on else "#d8d4c4"); if_icone(on)
	func if_icone(on: bool) -> void:
		if ic: ic.modulate = Color.BLACK if on else Color.WHITE
	func liga(v: bool) -> void:
		if v != ligado: ligado = v; pinta()
	func escreve(s: String) -> void:
		if l.text != s: l.text = s
	func aperta(_v: bool) -> void: pass
## botao redondo do controle: o texto vira desenho
class Bola extends Botao:
	var n := 0; var aro := ""; var baixo := false
	func _init(s: String, f: Callable, tam: int, a: String) -> void: super(s, f); n = tam; aro = a; l.visible = false; custom_minimum_size = Vector2.ZERO; texture_filter = TEXTURE_FILTER_NEAREST; add_theme_stylebox_override("panel", StyleBoxEmpty.new())
	func pinta() -> void: queue_redraw()
	func aperta(v: bool) -> void: baixo = v; queue_redraw()
	func escreve(s: String) -> void:
		if l.text != s: l.text = s; queue_redraw()
	func poe(c: Vector2) -> void: var p: float = UI.ctl.px; size = Vector2(n, n) * p; position = ((c - size / 2) / p).round() * p
	func _draw() -> void:
		if n: var on := ligado or ouro; var t := Controle.disco(n, l.text if Controle.ICO.has(l.text) else "MAO", "#d8c79a" if on else "#17191ed8", "#fff0c0" if on else aro, "#17130e" if on else "#e8e2cc", baixo); draw_texture_rect(t, Rect2(Vector2.ZERO, t.get_size() * UI.ctl.px), false)
class Barra extends Control:
	var b: Array; var nome := Label.new(); var val := Label.new(); var ok := true
	func _init(q: Array) -> void:
		b = q; custom_minimum_size = Vector2(300, 24); nome.text = q[2]; nome.label_settings = UI.letra(13, "#d8d4c4", true); val.label_settings = UI.letra(13, "#d8c79a", true); val.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT; add_child(nome); add_child(val); nome.position.y = 4; val.position.y = 4; mouse_filter = MOUSE_FILTER_IGNORE; UI.barras.append(self)
	func grupo() -> String: var m: String = "l" if Hist.lago() else "m"; return (m if Mundo.MP else "s") if b[0] == "*" else m if b[0] == "m" else b[0]
	func maximo() -> float: return 200.0 if b[1] == "shq" and not Mundo.MP else float(b[4])
	func trilho() -> Rect2: return Rect2(160, 0, size.x - 204, 24)
	func arrasta(p: Vector2) -> void:
		if b[0] == "m" and not Mundo.MP: return
		var r := trilho(); var v: float = snappedf(lerpf(b[3], maximo(), clampf((p.x - global_position.x - r.position.x) / r.size.x, 0, 1)), b[5]); Mundo.AJ[grupo()][b[1]] = v
		if Mundo.MP and b[1] in ["lin", "shg"] and Mundo.AJ[grupo()].shq == 0: Mundo.AJ[grupo()].shq = 50.0
		if b[0] == "g": Mundo.GR = true
		Mundo.ajusta(); UI.grao()
	func _process(_d: float) -> void:
		if is_visible_in_tree(): queue_redraw()
	func _draw() -> void:
		var v: float = Mundo.AJ[grupo()][b[1]]; var r := trilho(); var x := r.position.x + r.size.x * clampf((v - b[3]) / (maximo() - b[3]), 0, 1); val.text = String.num(v, 2); val.position.x = size.x - 38; val.size.x = 38; modulate.a = .35 if b[0] == "m" and not Mundo.MP or b[0] == "g" and not Mundo.GR else 1.0; draw_rect(Rect2(r.position.x, 11, r.size.x, 3), D.cor("#3a4148")); draw_rect(Rect2(r.position.x, 11, x - r.position.x, 3), D.cor("#d8c79a")); draw_rect(Rect2(x - 6, 5, 12, 14), D.cor("#d8c79a"))

var objA := ""; var objT := 0.0
var fonte: Font; var negrito: FontVariation
var botoes: Array = []; var barras: Array = []; var toque := false; var celular := false
var tela := TextureRect.new(); var graoR := ColorRect.new(); var escuro := ColorRect.new(); var R := Control.new()
var esq: VBoxContainer; var vidaR: Control; var resL: Label; var objL: Label; var itensR: HBoxContainer; var nav: Control; var ctl := Controle.new(); var ctlA := ""; var acaoL: Label; var nomeAcao := ""; var topo: HBoxContainer; var caixaAj: PanelContainer; var ajV: VBoxContainer; var ajR: ScrollContainer; var ajB: HBoxContainer
var bC: Botao; var bM: Botao; var bA: Botao; var bAcao: Botao; var bCad: Botao; var bTc: Botao; var bMp: Botao; var bGn: Botao; var bAj: Botao; var bSom: Botao; var bMala: Botao; var mala := Maleta.new(); var malaV: BoxContainer; var malaC: VBoxContainer; var malaN: Label; var malaM: Label; var malaS: Label; var malaA: Label; var malaG: TextureRect; var bEq: Botao; var bGi: Botao
var dicaL: Label; var avisoL: Label; var dicaT := 0.0; var avisoT := 0.0
var tampa := {}; var falaT: Label; var falaS: Label; var falaR: Label; var falaC: PanelContainer
var pzV: VBoxContainer; var pzT: TextureRect; var pzM: PanelContainer; var pzL: RichTextLabel; var pzB: HBoxContainer; var lista: VBoxContainer; var rolo: ScrollContainer; var cadO: Label
var abreP: VBoxContainer; var abreA: Label; var abreB: Label; var abreN := 0; var abreT := 0.0; var abreU := 0.0; var abreF := 1.0; var abreAlvo := 0.0; var abreS := 0.0
var dedos := {}; var margem := Vector4.ZERO; var tam := Vector2.ZERO; var icos := {}; var graoT := 0.0

func letra(t: int, c: String, b := false, sombra := false) -> LabelSettings:
	var s := LabelSettings.new(); s.font = negrito if b else fonte; s.font_size = t; s.font_color = D.cor(c)
	if sombra: s.outline_size = 4; s.outline_color = Color(0, 0, 0, .75)
	return s
func caixa(f: String, b: String, m: int) -> StyleBoxFlat: var s := StyleBoxFlat.new(); s.bg_color = D.cor(f); s.border_color = D.cor(b); s.set_border_width_all(2); s.content_margin_left = m; s.content_margin_right = m; s.content_margin_top = 4; s.content_margin_bottom = 4; return s
func icone(n: String) -> Texture2D:
	if not icos.has(n):
		var i := Image.create(8, 7, false, Image.FORMAT_RGBA8)
		for y in 7:
			for x in DES[n][y].length():
				if DES[n][y][x] == "x": i.set_pixel(x, y, D.cor("#e2c27a"))
		icos[n] = ImageTexture.create_from_image(i)
	return icos[n]
func rot(s: String, t: int, c: String, b := false, sombra := false) -> Label: var l := Label.new(); l.text = s; l.label_settings = letra(t, c, b, sombra); l.mouse_filter = Control.MOUSE_FILTER_IGNORE; return l
func nova(n: String, fundo: String) -> VBoxContainer:
	var c := ColorRect.new(); c.color = D.cor(fundo); c.set_anchors_preset(Control.PRESET_FULL_RECT); c.mouse_filter = Control.MOUSE_FILTER_IGNORE; c.visible = false; R.add_child(c); tampa[n] = c; var v := VBoxContainer.new(); v.set_anchors_preset(Control.PRESET_FULL_RECT); v.alignment = BoxContainer.ALIGNMENT_CENTER; v.add_theme_constant_override("separation", 10); c.add_child(v); return v
func centro(c: Control) -> Control: c.size_flags_horizontal = Control.SIZE_SHRINK_CENTER; return c
func linha(L: Array) -> HBoxContainer:
	var hb := HBoxContainer.new(); hb.add_theme_constant_override("separation", 8); centro(hb)
	for b in L: hb.add_child(b)
	return hb
func js(s: String): return JavaScriptBridge.eval(s) if OS.has_feature("web") else null

func _ready() -> void:
	fonte = load("res://dados/courier400.woff2"); negrito = FontVariation.new(); negrito.base_font = fonte; negrito.variation_embolden = .75
	celular = OS.has_feature("android") or str(js("''+matchMedia('(hover:hover) and (pointer:fine)').matches")) == "false"; toque = celular or str(js("''+matchMedia('(any-pointer:coarse)').matches")) == "true" or "--toque" in OS.get_cmdline_user_args(); celular = celular or "--toque" in OS.get_cmdline_user_args()
	var base := CanvasLayer.new(); base.layer = 0; add_child(base); layer = 2; tela.texture = Mundo.vp.get_texture(); tela.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; tela.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; base.add_child(tela); var pal := ShaderMaterial.new(); pal.shader = load("res://luz/paleta.gdshader"); pal.set_shader_parameter("lut", D.tex("lut")); tela.material = pal; escuro.color = Color.BLACK; escuro.set_anchors_preset(Control.PRESET_FULL_RECT); base.add_child(escuro)
	graoR.set_anchors_preset(Control.PRESET_FULL_RECT); graoR.material = Mundo.mat("grao"); graoR.visible = false; base.add_child(graoR)
	for c in [tela, escuro, graoR]: c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	R.set_anchors_preset(Control.PRESET_FULL_RECT); R.mouse_filter = Control.MOUSE_FILTER_IGNORE; add_child(R)
	esq = VBoxContainer.new(); esq.add_theme_constant_override("separation", 5); R.add_child(esq); esq.add_child(rot(VERSAO, 12, "#d9c79a", false, true)); vidaR = Control.new(); vidaR.custom_minimum_size = Vector2(80, 26); esq.add_child(vidaR); vidaR.draw.connect(desVida); resL = rot("", 12, "#d9c79a", false, true); objL = rot("", 13, "#d8d4c4", false, true); objL.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; itensR = HBoxContainer.new(); itensR.add_theme_constant_override("separation", 6)
	for c in [resL, objL, itensR]: esq.add_child(c)
	ctl.visible = false; R.add_child(ctl); nav = Control.new(); nav.mouse_filter = Control.MOUSE_FILTER_IGNORE; nav.set_anchors_preset(Control.PRESET_FULL_RECT); R.add_child(nav)
	bC = Bola.new("CORRER", func():
		Luta.toca1()
		if Luta.quer(): Luta.recp = true
		else: Luta.corre = not Luta.corre, 28, "#8f8b78")
	bM = Bola.new("MIRAR", func(): Luta.toca1(); Luta.mirT = not Luta.mirT, 28, "#8f8b78"); bA = Bola.new("BATER", func(): Luta.ataca(), 36, "#c4473a")
	for b in [bC, bM, bA]: b.noAperto = true; nav.add_child(b)
	acaoL = rot("", 14, "#ffe9b0", true, true); acaoL.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT; acaoL.visible = false; R.add_child(acaoL)
	bAcao = Bola.new("", Hist.usa, 28, "#fff0c0") if celular else Botao.new("", Hist.usa, 14, 56); bAcao.ouro = true; bAcao.pinta(); R.add_child(bAcao)
	topo = linha([]); topo.add_theme_constant_override("separation", 6); R.add_child(topo)
	bTc = Botao.new("TELA CHEIA", cheia, 13); bMp = Botao.new("MICROPÍXEL", func(): Mundo.MP = not Mundo.MP; Mundo.ajusta(); Mundo.guarda(); Luta.toca1(), 13); bGn = Botao.new("GRÃO", func(): Mundo.GR = not Mundo.GR; grao(); Mundo.guarda(); Luta.toca1(), 13); bAj = Botao.new("AJUSTES", func(): caixaAj.visible = not caixaAj.visible; Luta.toca1(), 13); bCad = Botao.new("CADERNO" if toque else "Q: CADERNO", caderno, 14); bMala = Botao.new("MALETA" if toque else "M: MALETA", maleta, 14)
	for b in [bTc, bMp, bGn, bAj, bMala, bCad]: topo.add_child(b)
	caixaAj = PanelContainer.new(); caixaAj.add_theme_stylebox_override("panel", caixa("#0c0e11e8", "#3a4148", 10)); caixaAj.visible = false; R.add_child(caixaAj); ajV = VBoxContainer.new(); ajV.add_theme_constant_override("separation", 0); ajR = ScrollContainer.new(); ajR.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED; ajR.mouse_filter = Control.MOUSE_FILTER_IGNORE; ajV.size_flags_horizontal = Control.SIZE_EXPAND_FILL; caixaAj.add_child(ajR); ajR.add_child(ajV); ajV.add_child(Botao.new("IDIOMA: PORTUGUÊS", lingua, 13, 36)); ajB = linha([]); ajV.add_child(ajB)
	for b in BAR: ajV.add_child(Barra.new(b))
	ajV.add_child(Botao.new("VOLTAR AO PADRÃO", func(): Mundo.AJ = Mundo.PAD.duplicate(true); Mundo.ajusta(); grao(); Mundo.guarda(), 13, 36))
	dicaL = rot("", 14, "#d9c79a", true, true); dicaL.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; dicaL.vertical_alignment = VERTICAL_ALIGNMENT_BOTTOM; R.add_child(dicaL); avisoL = rot("", 22, "#d8d4c4", true, true); avisoL.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; R.add_child(avisoL)
	# fala
	var v := nova("fala", "#00000000"); v.alignment = BoxContainer.ALIGNMENT_END; falaC = PanelContainer.new(); var s := caixa("#0c0e11f2", "#3a4148", 18); s.content_margin_top = 14; s.content_margin_bottom = 14; falaC.add_theme_stylebox_override("panel", s); centro(falaC); v.add_child(falaC); var u := VBoxContainer.new(); u.add_theme_constant_override("separation", 6); falaC.add_child(u); falaT = rot("", 18, "#e2c27a", true); falaS = rot("", 16, "#d8d4c4"); falaS.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; falaR = rot("Toque para continuar" if toque else "E ou clique para continuar", 14, "#a9a796")
	for c in [falaT, falaS, falaR]: u.add_child(c)
	var pe := Control.new(); pe.custom_minimum_size.y = 10; v.add_child(pe)
	# jogo dentro do jogo
	pzV = nova("painel", "#06070ac4"); pzV.add_theme_constant_override("separation", 8); pzM = PanelContainer.new(); s = caixa("#000000", "#2a3036", 2); s.content_margin_top = 2; s.content_margin_bottom = 2; pzM.add_theme_stylebox_override("panel", s); pzV.add_child(centro(pzM)); pzT = TextureRect.new(); pzT.texture = Pz.vp.get_texture(); pzT.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; pzT.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; pzM.add_child(pzT)
	pzL = RichTextLabel.new(); pzL.bbcode_enabled = true; pzL.scroll_active = false; pzL.mouse_filter = Control.MOUSE_FILTER_IGNORE; pzL.add_theme_font_override("normal_font", fonte); pzL.add_theme_font_override("bold_font", negrito); pzL.add_theme_font_size_override("normal_font_size", 15); pzL.add_theme_font_size_override("bold_font_size", 13); pzL.add_theme_color_override("default_color", D.cor("#d8d4c4")); pzV.add_child(centro(pzL)); pzB = linha([]); pzV.add_child(pzB)
	# maleta: grade de itens e, ao lado, o item escolhido
	v = nova("mala", "#06070ae0"); malaV = BoxContainer.new(); malaV.alignment = BoxContainer.ALIGNMENT_CENTER; malaV.add_theme_constant_override("separation", 14); v.add_child(centro(malaV)); mala.mouse_filter = Control.MOUSE_FILTER_IGNORE; mala.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; mala.size_flags_vertical = Control.SIZE_SHRINK_CENTER; malaV.add_child(centro(mala))
	malaC = VBoxContainer.new(); malaC.add_theme_constant_override("separation", 8); malaC.size_flags_vertical = Control.SIZE_SHRINK_CENTER; malaV.add_child(malaC); malaN = rot("", 20, "#e2c27a", true); malaM = rot("", 15, "#fff6d8", true); malaS = rot("", 14, "#d8d4c4"); malaA = rot("", 13, "#a9a796")
	malaG = TextureRect.new(); malaG.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; malaG.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; malaG.mouse_filter = Control.MOUSE_FILTER_IGNORE; malaG.size_flags_horizontal = Control.SIZE_SHRINK_BEGIN; malaC.add_child(malaG)   # caixa de municao grande
	for c in [malaN, malaM, malaS, malaA]: c.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; malaC.add_child(c)
	bEq = Botao.new("USAR", mala.equipa, 14); bGi = Botao.new("GIRAR", mala.roda, 14); var hb := linha([bEq, bGi, Botao.new("FECHAR", maleta, 14)]); hb.size_flags_horizontal = Control.SIZE_SHRINK_BEGIN; malaC.add_child(hb)
	# caderno
	v = nova("cader", "#06070ac4"); v.add_child(centro(rot("Caderno", 18, "#e2c27a", true))); cadO = rot("", 16, "#d8d4c4"); cadO.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; v.add_child(cadO); rolo = ScrollContainer.new(); rolo.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED; rolo.mouse_filter = Control.MOUSE_FILTER_IGNORE; v.add_child(centro(rolo)); lista = VBoxContainer.new(); lista.size_flags_horizontal = Control.SIZE_EXPAND_FILL; lista.add_theme_constant_override("separation", 8); rolo.add_child(lista)
	bSom = Botao.new("", func(): Som.liga(); Som.muda(not Som.mudo); bSom.icone("mudo" if Som.mudo else "som"); bSom.liga(not Som.mudo); Mundo.guarda()); bSom.icone("mudo" if Som.mudo else "som"); bSom.liga(not Som.mudo); v.add_child(linha([Botao.new("FECHAR", caderno), Botao.new("RECOMEÇAR", Hist.zera), bSom]))
	v = nova("ganhou", "#06070ac4"); v.add_child(centro(rot("Fim da fase 1", 26, "#e2c27a", true))); v.add_child(texto("Os cinco mortos saíram do mesmo cemitério. É para lá que a estrada leva.")); v.add_child(linha([Botao.new("JOGAR DE NOVO", Hist.zera)]))
	v = nova("comeco", "#06070ab8"); v.add_theme_constant_override("separation", 14); v.add_child(centro(rot("Começar por onde?", 22, "#e2c27a", true)))
	for q in [["LAGO NEGRO (NOVO)", func(): Hist.beira()], ["CASA DO FISCHER", func(): Hist.comecaAb()], ["CABANA", func(): Hist.limpa(); Hist.casa(); daEsc()]]: v.add_child(linha([Botao.new(q[0], func(): comeca(q[1]))]))
	v.add_child(linha([Botao.new("IDIOMA: PORTUGUÊS", lingua, 13)]))
	v = nova("fim", "#0b0508b8"); v.add_child(centro(rot("Você morreu", 34, "#c4473a", true))); v.add_child(centro(rot("Toque para tentar de novo" if toque else "Clique para tentar de novo", 16, "#d8d4c4")))
	abreP = nova("abre", "#000000"); abreA = rot("", 19, "#cfcabb"); abreA.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; abreA.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; abreB = rot("", 14, "#9a9484"); abreB.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; abreP.add_theme_constant_override("separation", 18); abreP.add_child(abreA); abreP.add_child(abreB)
	Som.muda(Som.mudo); grao(); get_window().size_changed.connect(mede); mede()
func texto(s: String) -> Label: var l := rot(s, 16, "#d8d4c4"); l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER; l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; return l
func mede() -> void:
	var W := get_window(); var d := 1.0
	if OS.has_feature("web"): d = DisplayServer.screen_get_scale()
	elif OS.has_feature("android"): d = clampf(DisplayServer.screen_get_dpi() / 160.0, 1, minf(W.size.x, W.size.y) / 340.0)
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--dpr="): d = float(a.substr(6))
	W.content_scale_factor = maxf(.5, d); tam = Vector2(W.size) / W.content_scale_factor; margem = Vector4.ZERO
	if OS.has_feature("android"): var s := DisplayServer.get_display_safe_area(); margem = Vector4(s.position.x, s.position.y, maxi(0, W.size.x - s.end.x), maxi(0, W.size.y - s.end.y)) / W.content_scale_factor
	arruma()
func arruma() -> void:
	var W := tam.x; var H := tam.y; var estreito := W <= 620; var M := margem
	if bMp.get_parent() != (ajB if estreito else topo): bMp.reparent(ajB if estreito else topo, false)
	if not estreito: topo.move_child(bMp, 1)
	if bGn.get_parent() != (ajB if estreito else topo): bGn.reparent(ajB if estreito else topo, false)
	if not estreito: topo.move_child(bGn, 2)
	ajB.visible = estreito; for b in barras: b.custom_minimum_size.y = clampf((H - 58 - M.y - 14 - 76 - (44 if estreito else 0)) / 8.0, 19, 24)
	for b in [bTc, bMp, bGn, bAj, bMala, bCad]: b.l.label_settings.font_size = 12 if W <= 760 else 13
	bTc.visible = not OS.has_feature("android")
	esq.position = Vector2(10 + M.x, 8 + M.y); objL.custom_minimum_size.x = W * (.27 if estreito and Hist.AB else .42)
	canto(topo, 1, 0, Vector2(12 + M.z, 8 + M.y)); canto(caixaAj, 1, 0, Vector2(12 + M.z, 58 + M.y)); caixaAj.custom_minimum_size.x = minf(330, W - 24); ajR.custom_minimum_size.y = minf(H - 58 - M.y - 14, barras[0].custom_minimum_size.y * 8 + 76 + (44 if estreito else 0)); caixaAj.reset_size()
	if celular: poeCtl()
	else: bAcao.set_anchors_preset(Control.PRESET_CENTER_BOTTOM); bAcao.grow_horizontal = Control.GROW_DIRECTION_BOTH; bAcao.grow_vertical = Control.GROW_DIRECTION_BEGIN; bAcao.offset_top = -40; bAcao.offset_bottom = -40; bAcao.offset_left = 0; bAcao.offset_right = 0
	dicaL.custom_minimum_size.x = W * (.55 if estreito else .44); dicaL.set_anchors_preset(Control.PRESET_BOTTOM_LEFT); dicaL.grow_vertical = Control.GROW_DIRECTION_BEGIN; dicaL.offset_left = 16 + M.x + (ctl.raio() * 2 + 12 if celular and not estreito else 0.0); dicaL.offset_right = dicaL.offset_left; dicaL.offset_bottom = -(190 if estreito else 14) - M.w; dicaL.offset_top = dicaL.offset_bottom
	avisoL.position = Vector2(0, H * .2); avisoL.size.x = W; falaC.custom_minimum_size.x = minf(640, W - 24); rolo.custom_minimum_size = Vector2(minf(560, W - 32), minf(H * .52, 330)); abreA.custom_minimum_size.x = minf(560, W - 56); centro(abreA)
	for c in [tampa.ganhou]:
		for l in c.get_child(0).get_children():
			if l is Label and l.autowrap_mode: l.custom_minimum_size.x = minf(560, W - 32); centro(l)
	if Pz.nome != "": medePz(Pz.atual())
	if Hist.lendo == "mala": mostraMala()
	if abreN == 3: abreA.label_settings.font_size = int(clampf(W * .12, 44, 96))
## lugar da alavanca e dos botoes. Com a gazua na tela os botoes ficam em fila, para nao cobrir a fechadura
func poeCtl() -> void:
	var f := get_window().content_scale_factor; ctl.px = maxf(1, roundf(2 * f)) / f; var c := tam - Vector2(54 + margem.z, 56 + margem.w); var fila: bool = Hist.solto() and tam.x > tam.y; ctlA = "%s%s" % [Hist.AB, Hist.solto()]
	ctl.casa = Vector2(16 + margem.x + ctl.raio(), tam.y - 16 - margem.w - ctl.raio()); bA.poe(c); bM.poe(c + Vector2(-76, 6)); bC.poe(c + (Vector2(-142, 6) if fila else Vector2(6, -76))); bAcao.poe(c + (Vector2.ZERO if Hist.AB else Vector2(-64, -64)))
func canto(c: Control, x: int, y: int, m: Vector2) -> void:
	c.set_anchors_preset([Control.PRESET_TOP_RIGHT, Control.PRESET_BOTTOM_RIGHT][y]); c.grow_horizontal = Control.GROW_DIRECTION_BEGIN; c.grow_vertical = Control.GROW_DIRECTION_BEGIN if y else Control.GROW_DIRECTION_END
	c.offset_right = -m.x; c.offset_left = -m.x; c.offset_top = -m.y if y else m.y; c.offset_bottom = c.offset_top
func desVida() -> void:
	for i in 6: vidaR.draw_rect(Rect2(i * 13, 1, 10, 10), D.cor("#a5362c" if i < Luta.h.hp else "#33343a")); vidaR.draw_rect(Rect2(i * 13 - 1, 0, 12, 12), D.cor("#0d0d11"), false, 1)
	if Luta.h.arma:
		for i in Luta.TUBO: vidaR.draw_rect(Rect2(i * 11, 15, 8, 11), D.cor("#a5362c" if i < Luta.h.pc else "#33343a")); vidaR.draw_rect(Rect2(i * 11, 23, 8, 3), D.cor("#d8b25a" if i < Luta.h.pc else "#33343a"))
		return
	for i in 8: vidaR.draw_rect(Rect2(i * 7, 15, 4, 11), D.cor("#d8b25a" if i < Luta.h.pente else "#33343a"))
func itens(L: Array) -> void:
	for c in itensR.get_children(): c.queue_free()
	for n in L: var t := TextureRect.new(); t.texture = icone(n); t.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE; t.custom_minimum_size = Vector2(16, 14); t.mouse_filter = Control.MOUSE_FILTER_IGNORE; itensR.add_child(t)
func dica(s: String, t := 4.0) -> void: dicaL.text = s; dicaT = t
func aviso(s: String) -> void: avisoL.text = s; avisoT = 1.7
func fala(t: String, s: String) -> void: falaT.text = t; falaS.text = s; tampa.fala.visible = true
func fecha() -> void:
	for n in ["fala", "painel", "cader", "mala", "ganhou", "fim", "comeco"]: tampa[n].visible = false
func morreu(v: bool) -> void: tampa.fim.visible = v
func venceu() -> void: tampa.ganhou.visible = true
func comeca(fn: Callable) -> void: tampa.comeco.visible = false; Hist.lendo = ""; Som.liga(); fn.call()
func escolhe() -> void: fecha(); Hist.lendo = "abre"; tampa.comeco.visible = true   # so no link de teste
func legenda(a: String, b: String) -> void: pzL.text = "[center][b]%s[/b] %s[/center]" % [D.t(a), D.t(b)] if a != "" else ""
func medePz(P: Joguinho) -> void:
	var W := tam.x; var H := tam.y; var r := float(P.w) / P.h; var L := minf(minf(P.w * 5, W * .94), r * H * .72); var c: ColorRect = tampa.painel; var solto := Pz.nome == "gazua"; var emPe := H > W
	if solto: L = W - 24 if emPe else minf(minf(W * .47, (H - 226) * r), 620)
	if Pz.nome == "ovo": L = minf(minf(W * .94, 1200), (H - 150) * r)
	pzT.custom_minimum_size = Vector2(L, L / r); c.color = Color.TRANSPARENT if solto else D.cor("#06070ac4"); pzV.alignment = BoxContainer.ALIGNMENT_BEGIN if solto else BoxContainer.ALIGNMENT_CENTER; pzV.offset_top = (118.0 if emPe else 62.0) + margem.y if solto else 0.0; pzV.offset_right = -12 - margem.z if solto else 0.0
	for n in [pzM, pzB]: n.size_flags_horizontal = Control.SIZE_SHRINK_END if solto else Control.SIZE_SHRINK_CENTER
	pzL.visible = Pz.nome == "ovo"; pzL.custom_minimum_size = Vector2(minf(W * .94, 900), 42)
func painel(P: Joguinho) -> void:
	for b in pzB.get_children(): botoes.erase(b); b.queue_free()
	for q in P.bt + [["sai", "Sair", Hist.fecha]]: var b := Botao.new("", q[2]); b.icone(q[0]); pzB.add_child(b)
	legenda("", ""); medePz(P); tampa.painel.visible = true
func caderno() -> void:
	Luta.toca1()
	if Hist.lendo != "":
		if Hist.lendo == "cad": Hist.fecha()
		return
	Hist.lendo = "cad"; Hist.leT = D.agora(); Luta.solta(); Hist.nova = false
	for c in lista.get_children(): c.queue_free()
	var L: Array = Hist.PISTAS.keys().filter(Hist.tem).map(func(k): return "· " + D.t(Hist.PISTAS[k]))
	for s in L if L.size() else ["Nenhuma pista ainda. Examine as coisas da casa."]: var l := rot(s, 15, "#d8d4c4"); l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; l.size_flags_horizontal = Control.SIZE_EXPAND_FILL; lista.add_child(l)
	cadO.text = D.t(Hist.obj) + "."; rolo.scroll_vertical = 0; tampa.cader.visible = true
## a maleta: toca na arma e ela vai para a mao
func maleta() -> void:
	Luta.toca1()
	if Hist.lendo != "":
		if Hist.lendo == "mala": Som.toca("trava"); Hist.fecha()
		return
	if Hist.AB or Hist.tr != null or Luta.h.m == "morre": return
	Hist.lendo = "mala"; Hist.leT = D.agora(); Luta.solta(); Som.toca("trava"); mostraMala(); tampa.mala.visible = true
func mostraMala() -> void:
	mala.arruma(); var px := get_window().content_scale_factor; var emPe := tam.y > tam.x; var F := Maleta.FOLHA; var L := tam.x - 20 - margem.x - margem.z - (0.0 if emPe else 254.0); var A := tam.y - 16 if not emPe else tam.y - 346
	mala.esc_ = maxf(1, floorf(minf(L * px / F.x, A * px / F.y))) / px; mala.custom_minimum_size = F * mala.esc_; malaV.vertical = emPe; malaC.custom_minimum_size.x = F.x * mala.esc_ if emPe else 240.0; malaC.custom_minimum_size.y = 330.0 if emPe else 0.0; dizMala()   # em pe, altura fixa: a maleta nao pula quando o texto muda
func dizMala() -> void:
	var n := mala.sel; var i: Dictionary = Maleta.ITEM[n]; var h = Luta.h; var a := mala.arma(n); malaN.text = i.nome; malaS.text = i.txt
	malaM.text = (D.t("Carregada %d de %d") + "\n" + D.t("Reserva %d")) % ([h.pc, Luta.TUBO, h.rc] if a else [h.pente, Luta.PENTE, h.res]) if a >= 0 else D.t("%d na maleta") % (h.res if n == "bal" else h.rc) if n != "lan" else "Sempre na mão"
	malaG.visible = n in ["bal", "car"]; malaA.visible = not malaG.visible
	if malaG.visible: var px := get_window().content_scale_factor; malaG.texture = D.tex("m_g" + n); malaG.custom_minimum_size = malaG.texture.get_size() * maxf(1, floorf(minf(malaC.custom_minimum_size.x * px / 200, 170 * px / 136))) / px
	bEq.visible = a >= 0; bEq.escreve("NA MÃO" if a == h.arma else "USAR"); bEq.liga(a == h.arma); malaA.text = "Arraste para organizar" if toque else "Arraste para organizar. R gira"
func lingua() -> void: D.fala(D.LINGUAS[(D.LINGUAS.find(D.lingua) + 1) % D.LINGUAS.size()]); Mundo.guarda(); Luta.toca1()   # os textos trocam na hora
func daEsc() -> void:   # so no link de teste: comeca com a escopeta na maleta
	if not Hist.tem("esc"): Hist.ganhaEsc(); Hist.dep = func(): dica("A escopeta está na MALETA. Toque nela e em USAR" if toque else "A escopeta está na maleta. Aperte M, ou 1 e 2 para trocar", 8)
func cheia() -> void:
	Luta.toca1()
	if OS.has_feature("web"): js("(async()=>{try{if(document.fullscreenElement||document.webkitFullscreenElement){await(document.exitFullscreen||document.webkitExitFullscreen).call(document);return}const d=document.documentElement;await(d.requestFullscreen||d.webkitRequestFullscreen).call(d,{navigationUI:'hide'});try{await screen.orientation.lock('landscape')}catch(e){}}catch(e){}})()")
	else: DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN else DisplayServer.WINDOW_MODE_FULLSCREEN)
func grao() -> void:
	graoR.visible = Mundo.GR; var m: ShaderMaterial = graoR.material; m.set_shader_parameter("px", maxf(1, roundf(get_window().content_scale_factor * .6)) * Mundo.AJ.g.tam); m.set_shader_parameter("esp", Mundo.AJ.g.esp); m.set_shader_parameter("forte", Mundo.AJ.g.forte / 100)

# ---------- tela preta, versiculo, titulo
func abertura() -> void: Hist.lendo = "abre"; tampa.abre.visible = true; tampa.abre.modulate.a = 1; abreN = 0; abreU = -1e9; proxAbre()
func proxAbre() -> void:
	if D.agora() - abreU < 500 or abreN > 3: return
	abreU = D.agora(); abreN += 1; abreT = 0; abreS = .06 if abreN == 1 else .7; abreAlvo = 0
	if abreN > 1: Luta.toca1()
	if abreN == 2: Som.chuvaDaAbertura()
	if abreN == 4: Hist.lendo = ""; aviso("Grayfog, Oregon. 1996")
func quadroAbre(dt: float) -> void:
	var c: ColorRect = tampa.abre
	if not c.visible: return
	if abreN == 4:
		c.modulate.a = maxf(0, c.modulate.a - dt / .9)
		if c.modulate.a <= 0: c.visible = false
		return
	if abreS > 0:
		abreS -= dt
		if abreS <= 0:
			abreAlvo = 1; abreP.modulate.a = 0; var L := abreA.label_settings; L.font = negrito if abreN == 3 else fonte; L.font_size = [16, 19, int(clampf(tam.x * .12, 44, 96))][abreN - 1]; abreA.text = ["Toque para começar" if toque else "Clique para começar", "“Naqueles dias, os homens buscarão a morte e não a acharão; desejarão morrer, mas a morte fugirá deles.”", "GRAYFOG"][abreN - 1]; abreB.text = "Apocalipse 9:6" if abreN == 2 else ""; abreB.visible = abreN == 2
	abreP.modulate.a = move_toward(abreP.modulate.a, abreAlvo, dt / (1.4 if abreAlvo else .6)); abreT += dt
	if abreN == 2 and abreT > 9.2 or abreN == 3 and abreT > 4.3: abreU = -1e9; proxAbre()

func quadro(dt: float) -> void:
	quadroAbre(dt); var h = Luta.h; var lendo: bool = Hist.lendo != "" and not Hist.solto(); var solto: bool = Hist.solto(); var ab: bool = Hist.AB; var aj := caixaAj.visible; var W := get_window()
	tela.size = Vector2(Mundo.vp.size) * Mundo.K / W.content_scale_factor; escuro.color.a = 0.0 if Hist.tr == null else minf(1, Hist.tr.t / .2 if Hist.tr.t < .22 else (.5 - Hist.tr.t) / .2)
	var m: bool = Luta.quer(); bC.escreve("RECARREGAR" if m else "CORRER"); bC.liga(not m and Luta.corre); bM.escreve("MIRAR"); bM.liga(m); bA.escreve("ATIRAR" if m else "BATER"); bMp.escreve("MICROPÍXEL" if Mundo.MP else "SHADER"); bMp.liga(Mundo.MP); bGn.liga(Mundo.GR); bAj.liga(aj); bCad.l.label_settings.font_color = D.cor("#f0d48a" if Hist.nova else "#d8d4c4")
	bTc.escreve("SAIR" if DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN else "TELA" if tam.x <= 620 else "TELA CHEIA")
	ctl.visible = celular and not lendo and not aj and tampa.abre.visible == false; nav.visible = ctl.visible and not ab; topo.visible = not solto and Hist.lendo in ["", "fala"]; bCad.visible = not ab; bMala.visible = not ab; caixaAj.modulate.a = 1.0 if topo.visible else 0.0; bAcao.visible = Hist.foco != null and not lendo and not solto and not aj and Hist.tr == null
	if bAcao.visible: var ja: bool = Hist.visto(Hist.foco); var nm := D.t(Hist.foco.nome); nm = D.t("Rever %s") % nm.substr(nm.find(" ") + 1) if ja else nm; nomeAcao = nm; bAcao.modulate.a = .7 if ja else 1.0
	if bAcao.visible and celular: acaoL.text = nomeAcao; acaoL.size = acaoL.get_minimum_size(); acaoL.position = bAcao.position + Vector2(-8 - acaoL.size.x, (bAcao.size.y - acaoL.size.y) / 2) if tam.x > 620 else Vector2(tam.x - 16 - margem.z - acaoL.size.x, minf(bAcao.position.y, tam.y if ab else bC.position.y) - 26)
	elif bAcao.visible: bAcao.escreve("E: " + nomeAcao)
	acaoL.visible = bAcao.visible and celular
	if celular and ctlA != "%s%s" % [ab, solto]: poeCtl()
	if bAcao.visible and bAcao.ouro == Hist.visto(Hist.foco): bAcao.ouro = not bAcao.ouro; bAcao.pinta()
	vidaR.visible = not ab; resL.visible = not ab; itensR.visible = not ab; resL.text = D.t("Cartuchos %d" if h.arma else "Reserva %d") % Luta.reserva(); objL.text = "> " + D.t(Hist.obj) if Hist.obj != "" else ""; objT = 0.0 if objA != Hist.obj else objT + dt; objA = Hist.obj; objL.label_settings.font_color = D.cor("#ffcf4a") if objT < 6 and int(objT * 3) % 2 == 0 or objT > 6 else D.cor("#fff6d8"); vidaR.queue_redraw()
	dicaT -= dt; dicaL.modulate.a = move_toward(dicaL.modulate.a, 1.0 if dicaT > 0 and not lendo else 0.0, dt * 2.5); avisoT -= dt; avisoL.modulate.a = move_toward(avisoL.modulate.a, 1.0 if avisoT > 0 else 0.0, dt * 2)
	if graoR.visible:
		graoT -= dt
		if graoT < 0: graoT = .083; graoR.material.set_shader_parameter("salto", Vector2(randf(), randf()))

# ---------- entrada
func botaoEm(p: Vector2) -> Botao:
	var T: Control = null
	for n in ["fala", "painel", "cader", "mala", "ganhou", "comeco", "abre"]:
		if tampa[n].visible and not (n == "painel" and Hist.solto()): T = tampa[n]
	for i in range(botoes.size() - 1, -1, -1):
		var b: Botao = botoes[i]
		if is_instance_valid(b) and b.is_visible_in_tree() and b.get_global_rect().has_point(p) and (T == null or T.is_ancestor_of(b)): return b
	return null
func noPainel(p: Vector2) -> Vector2: var r := pzT.get_global_rect(); var P := Pz.atual(); return (p - r.position) * Vector2(P.w, P.h) / r.size
func desce(id: int, p: Vector2, dir := false) -> void:
	var b := botaoEm(p)
	if b:
		b.aperta(true)
		if b.noAperto: Hist.larga(); b.fn.call(); dedos[id] = ["a", b]
		else: dedos[id] = ["b", b]
		return
	if Hist.lendo == "mala":
		if mala.get_global_rect().has_point(p): dedos[id] = ["m"]; mala.baixa(p - mala.global_position)
		else: dedos[id] = ["nada"]
		return
	if caixaAj.is_visible_in_tree() and caixaAj.modulate.a > 0:
		for s in barras:
			if s.get_global_rect().grow(2).has_point(p): dedos[id] = ["s", s]; s.arrasta(p); return
		if caixaAj.get_global_rect().has_point(p): dedos[id] = ["nada"]; return
	dedos[id] = ["nada"]
	if tampa.abre.visible and Hist.lendo == "abre": proxAbre(); return
	if Hist.lendo == "fala": dedos[id] = ["fala"]; return
	if Hist.lendo == "cad": dedos[id] = ["rolo", p.y]; return
	if Hist.lendo == "pz" and pzM.get_global_rect().has_point(p): dedos[id] = ["p"]; Pz.baixa(noPainel(p)); return
	if Hist.lendo != "" and not Hist.solto(): return
	if id < 0:
		Luta.rato = p; Luta.ratoOn = true
		if Hist.AB: Luta.toca1(); return
		Hist.larga()
		if dir: Luta.toca1(); Luta.mirM = true; dedos[id] = ["mira"]
		else: Luta.ataca()
		return
	Luta.ratoOn = false; Hist.larga(); Luta.toca1()
	if Luta.quer() and (p.x > tam.x * .45 or Luta.dedo != null):
		if Luta.laz == null: Luta.laz = {id = id, p = p}
	elif Luta.dedo == null: var o := ctl.origem(p); Luta.dedo = {id = id, o = o, v = p - o}
func anda(id: int, p: Vector2) -> void:
	if id < 0: Luta.rato = p; Luta.ratoOn = true
	var q: Array = dedos.get(id, ["nada"])
	match q[0]:
		"s": q[1].arrasta(p)
		"m": mala.move(p - mala.global_position)
		"p":
			if Pz.nome != "": Pz.move(noPainel(p))
		"rolo": rolo.scroll_vertical -= int(p.y - q[1]); q[1] = p.y
	if Luta.laz != null and Luta.laz.id == id: var k: float = 1.25 * get_window().content_scale_factor / Mundo.K; Luta.h.ox += (p.x - Luta.laz.p.x) * k; Luta.h.oy += (p.y - Luta.laz.p.y) * k; Luta.laz.p = p
	elif Luta.dedo != null and Luta.dedo.id == id: Luta.dedo.o = ctl.puxa(Luta.dedo.o, p); Luta.dedo.v = p - Luta.dedo.o
func sobe(id: int, p: Vector2) -> void:
	var q: Array = dedos.get(id, ["nada"]); dedos.erase(id)
	if q[0] in ["a", "b"] and is_instance_valid(q[1]): q[1].aperta(false)
	match q[0]:
		"b":
			if is_instance_valid(q[1]) and q[1].is_visible_in_tree() and q[1].get_global_rect().grow(6).has_point(p): q[1].fn.call()
		"s": Mundo.guarda()
		"p": Pz.solta()
		"m": mala.solta()
		"fala":
			if Hist.lendo == "fala": Hist.usa()
	if Luta.laz != null and Luta.laz.id == id: Luta.laz = null
	if Luta.dedo != null and Luta.dedo.id == id: Luta.dedo = null
func _input(e: InputEvent) -> void:
	if e is InputEventScreenTouch:
		if e.pressed: desce(e.index, e.position)
		else: sobe(e.index, e.position)
	elif e is InputEventScreenDrag: anda(e.index, e.position)
	elif e is InputEventMouseButton:
		if e.device == InputEvent.DEVICE_ID_EMULATION: return
		if e.button_index == MOUSE_BUTTON_LEFT:
			if e.pressed: desce(-1, e.position)
			else: sobe(-1, e.position)
		elif e.button_index == MOUSE_BUTTON_RIGHT:
			if e.pressed: desce(-2, e.position, true)
			else: Luta.mirM = false; sobe(-2, e.position)
		elif Hist.lendo == "cad" and e.pressed: rolo.scroll_vertical += 40 if e.button_index == MOUSE_BUTTON_WHEEL_DOWN else -40
	elif e is InputEventMouseMotion:
		if e.device != InputEvent.DEVICE_ID_EMULATION: anda(-1, e.position)
	elif e is InputEventKey: tecla(e)
func tecla(e: InputEventKey) -> void:
	var k: int = e.physical_keycode if e.physical_keycode else e.keycode
	if not e.pressed: Luta.T.erase(k); return
	var ok := k in [KEY_E, KEY_SPACE, KEY_ENTER]
	if tampa.abre.visible and Hist.lendo == "abre":
		if ok and not e.echo: proxAbre()
		return
	if Hist.AB and Hist.lendo == "" and k in [KEY_SPACE, KEY_J, KEY_R, KEY_I, KEY_C, KEY_Q, KEY_M, KEY_1, KEY_2]: return
	if Hist.solto() and not e.echo and k in [KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN, KEY_W, KEY_A, KEY_S, KEY_D, KEY_R, KEY_I, KEY_C, KEY_J, KEY_SPACE]: Hist.larga()
	if Hist.lendo != "":
		if Pz.nome == "cofre" and k in [KEY_LEFT, KEY_RIGHT]: Luta.T[k] = true
		if e.echo: return
		if k == KEY_ESCAPE or k == KEY_Q and Hist.lendo == "cad" or k == KEY_M and Hist.lendo == "mala":
			if not Hist.lendo in ["fim", "abre"] and D.agora() - Hist.leT > 250: Hist.fecha()
		elif Hist.lendo == "mala" and k in [KEY_1, KEY_2]: Luta.troca(int(k == KEY_2)); dizMala()
		elif Hist.lendo == "mala" and k == KEY_R: mala.roda()
		elif Hist.lendo == "mala" and ok: mala.equipa()
		elif ok and Hist.lendo == "fala": Hist.usa()
		return
	if e.echo: return
	match k:
		KEY_E: Hist.usa(); return
		KEY_Q: caderno(); return
		KEY_M: maleta(); return
		KEY_1: Luta.troca(0); return
		KEY_2: Luta.troca(1); return
	Luta.T[k] = true
	match k:
		KEY_SPACE, KEY_J: Luta.ataca()
		KEY_R: Luta.toca1(); Luta.recp = true
		_: Luta.toca1()
func _notification(o: int) -> void:
	if o == NOTIFICATION_APPLICATION_FOCUS_OUT or o == NOTIFICATION_WM_WINDOW_FOCUS_OUT: Luta.solta()
	elif o == NOTIFICATION_WM_GO_BACK_REQUEST:   # botao voltar do Android
		if Hist.lendo in ["fala", "pz", "cad", "mala"]: Hist.fecha()
		else: Hist.salva(); get_tree().quit()
	elif o == NOTIFICATION_APPLICATION_PAUSED: Luta.solta()
