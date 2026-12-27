import re
s=open('telas.gd').read()
def t(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index("	# maleta das armas\n");j=s.index("	# caderno\n");s=s[:i]+'''	# maleta: grade de itens e, ao lado, o item escolhido
	v = nova("mala", "#06070ae0"); malaV = BoxContainer.new(); malaV.alignment = BoxContainer.ALIGNMENT_CENTER; malaV.add_theme_constant_override("separation", 14); v.add_child(centro(malaV)); mala.mouse_filter = Control.MOUSE_FILTER_IGNORE; mala.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST; mala.size_flags_vertical = Control.SIZE_SHRINK_CENTER; malaV.add_child(centro(mala))
	malaC = VBoxContainer.new(); malaC.add_theme_constant_override("separation", 8); malaC.size_flags_vertical = Control.SIZE_SHRINK_CENTER; malaV.add_child(malaC); malaN = rot("", 20, "#e2c27a", true); malaM = rot("", 15, "#fff6d8", true); malaS = rot("", 14, "#d8d4c4"); malaA = rot("", 13, "#a9a796")
	for c in [malaN, malaM, malaS, malaA]: c.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART; malaC.add_child(c)
	bEq = Botao.new("USAR", mala.equipa, 14); bGi = Botao.new("GIRAR", mala.roda, 14); var hb := linha([bEq, bGi, Botao.new("FECHAR", maleta, 14)]); hb.size_flags_horizontal = Control.SIZE_SHRINK_BEGIN; malaC.add_child(hb)
'''+s[j:]
t("var malaT: TextureRect; var vaos: Array = []; var malaN: Label; var malaC: Label\n","var mala := Maleta.new(); var malaV: BoxContainer; var malaC: VBoxContainer; var malaN: Label; var malaM: Label; var malaS: Label; var malaA: Label; var bEq: Botao; var bGi: Botao\n")
i=s.index("func mostraMala()");j=s.index("func daEsc()");s=s[:i]+'''func mostraMala() -> void:
	mala.arruma(); var px := get_window().content_scale_factor; var emPe := tam.y > tam.x; var F := Maleta.FOLHA; var L := tam.x - 20 - margem.x - margem.z - (0.0 if emPe else 254.0); var A := tam.y - 16 if not emPe else tam.y - 250
	mala.esc_ = maxf(1, floorf(minf(L * px / F.x, A * px / F.y))) / px; mala.custom_minimum_size = F * mala.esc_; malaV.vertical = emPe; malaC.custom_minimum_size.x = F.x * mala.esc_ if emPe else 240.0; dizMala()
func dizMala() -> void:
	var n := mala.sel; var i: Dictionary = Maleta.ITEM[n]; var h = Luta.h; var a := mala.arma(n); malaN.text = i.nome; malaS.text = i.txt
	malaM.text = "Carregada %d de %d\\nReserva %d" % ([h.pc, Luta.TUBO, h.rc] if a else [h.pente, Luta.PENTE, h.res]) if a >= 0 else "%d na maleta" % (h.res if n == "bal" else h.rc) if n != "lan" else "Sempre na mão"
	bEq.visible = a >= 0; bEq.escreve("NA MÃO" if a == h.arma else "USAR"); bEq.liga(a == h.arma); malaA.text = "Arraste para organizar" if toque else "Arraste para organizar. R gira"
'''+s[j:]
t('	if caixaAj.is_visible_in_tree() and caixaAj.modulate.a > 0:','	if Hist.lendo == "mala":\n		if mala.get_global_rect().has_point(p): dedos[id] = ["m"]; mala.baixa(p - mala.global_position)\n		else: dedos[id] = ["nada"]\n		return\n	if caixaAj.is_visible_in_tree() and caixaAj.modulate.a > 0:')
t('		"s": q[1].arrasta(p)\n','		"s": q[1].arrasta(p)\n		"m": mala.move(p - mala.global_position)\n')
t('elif Hist.lendo == "mala" and k in [KEY_1, KEY_2]: pegaArma(int(k == KEY_2))','elif Hist.lendo == "mala" and k in [KEY_1, KEY_2]: Luta.troca(int(k == KEY_2)); dizMala()\n		elif Hist.lendo == "mala" and k == KEY_R: mala.roda()\n		elif Hist.lendo == "mala" and ok: mala.equipa()')
s=s.replace("Toque nela para trocar de arma","Toque nela e em USAR")
i=s.index("func sobe(");print(s[i:i+900])
open('telas.gd','w').write(s)
h=open('historia.gd').read()
h=h.replace("arma = Luta.h.arma, pc","arma = Luta.h.arma, mala = UI.mala.lug, pc").replace("h.rc = int(o.get(\"rc\", 0));","h.rc = int(o.get(\"rc\", 0)); UI.mala.lug = {}\n	for q in o.get(\"mala\", {}): var l: Array = o.mala[q]; UI.mala.lug[q] = [int(l[0]), int(l[1]), int(l[2])]\n	");open('historia.gd','w').write(h)
