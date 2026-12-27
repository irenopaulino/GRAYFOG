class_name Maleta extends Control
## Maleta em grade: cada item ocupa quadros. Arrasta para mudar de lugar, gira, toca duas vezes para por na mao
const LG := 10; const AL := 5; const Q := 28; const BORDA := 12; const FOLHA := Vector2(304, 164)
const ITEM := {
	esc = {w = 8, h = 2, nome = "Escopeta", txt = "De bombear. De perto, joga longe quem vier e quem estiver atrás."},
	pis = {w = 3, h = 2, nome = "Pistola", txt = "Nove milímetros. É minha, não da polícia. Por isso ainda está comigo."},
	lan = {w = 2, h = 1, nome = "Lanterna", txt = "Pesada. Ilumina, e bate quando a munição acaba."},
	bal = {w = 2, h = 1, nome = "Balas Night Eagle 9mm", txt = "Encamisadas, 115 grãos. Servem na pistola."},
	car = {w = 2, h = 1, nome = "Cartuchos Night Eagle 12", txt = "Chumbo grosso, 9 por tiro. Servem na escopeta."}}
var lug := {}          # item: [coluna, linha, girado]
var sel := "pis"; var pega := ""; var gira := 0; var dedo := Vector2.ZERO; var agarra := Vector2.ZERO; var mexeu := false; var ini := Vector2.ZERO; var esc_ := 1.0; var ult := 0.0

func tem(n: String) -> bool:
	match n:
		"esc": return Hist.tem("esc")
		"bal": return Luta.h.res > 0
		"car": return Luta.h.rc > 0
	return true
func lado(n: String, g: int) -> Vector2i: var i: Dictionary = ITEM[n]; return Vector2i(i.h, i.w) if g else Vector2i(i.w, i.h)
func cabe(n: String, x: int, y: int, g: int) -> bool:
	var a := Rect2i(Vector2i(x, y), lado(n, g))
	if not Rect2i(0, 0, LG, AL).encloses(a): return false
	for m in lug:
		if m != n and tem(m) and a.intersects(Rect2i(Vector2i(lug[m][0], lug[m][1]), lado(m, lug[m][2]))): return false
	return true
func acha(n: String) -> bool:
	for g in 2:
		for y in AL:
			for x in LG:
				if cabe(n, x, y, g): lug[n] = [x, y, g]; return true
	return false
func arruma() -> void:   # item novo procura vaga; se nada couber, a maleta toda se organiza
	for n in ITEM:
		if not tem(n): lug.erase(n)
	for n in ITEM:
		if tem(n) and not lug.has(n) and not acha(n): lug = {}; ITEM.keys().map(func(m): return tem(m) and acha(m)); break
	if not tem(sel): sel = "pis"
func casa(p: Vector2) -> Vector2: return (p / esc_ - Vector2(BORDA, BORDA)) / Q
func sob(p: Vector2) -> String:
	var c := casa(p)
	for n in lug:
		if Rect2(Vector2(lug[n][0], lug[n][1]), Vector2(lado(n, lug[n][2]))).has_point(c): return n
	return ""
func alvo() -> Vector2i: var c := casa(dedo) - agarra; return Vector2i(roundi(c.x), roundi(c.y))
func baixa(p: Vector2) -> void:
	var n := sob(p)
	if n == "": return
	var dupla := n == sel and D.agora() - ult < 380; ult = D.agora(); sel = n; pega = n; gira = lug[n][2]; dedo = p; ini = p; mexeu = false; agarra = casa(p) - Vector2(lug[n][0], lug[n][1]); Som.toca("tic")
	if dupla: equipa()
	UI.dizMala()
func move(p: Vector2) -> void:
	dedo = p
	if pega != "" and p.distance_to(ini) > 7: mexeu = true
func solta() -> void:
	if pega != "" and mexeu:
		var a := alvo()
		if cabe(pega, a.x, a.y, gira): lug[pega] = [a.x, a.y, gira]; Som.toca("pegaMetal" if pega in ["esc", "pis", "lan"] else "pega", .5)
		else: Som.toca("seco", .5)
	pega = ""; mexeu = false; UI.dizMala()
func roda() -> void:
	if pega != "" and mexeu: gira = 1 - gira; agarra = Vector2(agarra.y, agarra.x); Som.toca("tic"); return
	if not lug.has(sel): return
	var l: Array = lug[sel]; var g: int = 1 - l[2]; var melhor := 99; var r := []
	for y in AL:   # gira no lugar ou na vaga mais perto
		for x in LG:
			var d: int = absi(x - l[0]) + absi(y - l[1])
			if d < melhor and cabe(sel, x, y, g): melhor = d; r = [x, y, g]
	if r.size(): lug[sel] = r; Som.toca("tic")
	else: Som.toca("seco", .5); UI.malaA.text = "Não cabe deitado aí. Abra espaço." if l[2] else "Não cabe em pé aí. Abra espaço."
func arma(n: String) -> int: return ["pis", "esc"].find(n)
func equipa() -> void:
	if arma(sel) >= 0: Luta.troca(arma(sel)); UI.dizMala()
func _process(_d: float) -> void:
	if is_visible_in_tree(): queue_redraw()
func figura(n: String, p: Vector2, g: int, cor: Color) -> void:   # p e o canto na folha, em pontos
	var t := D.tex("m_" + n); var s := t.get_size()
	if g: draw_set_transform((p + Vector2(s.y, 0)) * esc_, PI / 2, Vector2.ONE * esc_)
	else: draw_set_transform(p * esc_, 0, Vector2.ONE * esc_)
	draw_texture(t, Vector2.ZERO, cor); draw_set_transform(Vector2.ZERO)
func quadros(r: Rect2, cor: Color, cheio := true) -> void: r = Rect2((r.position * Q + Vector2(BORDA, BORDA)) * esc_, r.size * Q * esc_); draw_rect(r, cor, cheio, -1.0 if cheio else maxf(2, esc_))
func _draw() -> void:
	draw_texture_rect(D.tex("m_caso"), Rect2(Vector2.ZERO, FOLHA * esc_), false); var leva := pega != "" and mexeu
	for n in lug:
		if leva and n == pega: continue
		var l: Array = lug[n]; var c := Vector2(l[0], l[1]); var r := Rect2(c, Vector2(lado(n, l[2]))); var naMao: bool = arma(n) == Luta.h.arma
		quadros(r, D.cor("#d8c79a33" if naMao else "#0a0b0e40"))
		if n == sel and not leva: quadros(r, D.cor("#ffcf4a"), false)
		var p := c * Q + Vector2(BORDA, BORDA); figura(n, p + Vector2(2, 3), l[2], Color(0, 0, 0, .5)); figura(n, p, l[2], Color.WHITE)
		if n in ["bal", "car"]:
			var s := str(Luta.h.res if n == "bal" else Luta.h.rc); var f := maxi(11, int(9 * esc_)); var b := (p + Vector2(lado(n, l[2])) * Q) * esc_; draw_string_outline(UI.negrito, b - Vector2(f * .62 * s.length() + 3, 4), s, HORIZONTAL_ALIGNMENT_LEFT, -1, f, 5, Color.BLACK); draw_string(UI.negrito, b - Vector2(f * .62 * s.length() + 3, 4), s, HORIZONTAL_ALIGNMENT_LEFT, -1, f, D.cor("#ffe9b0"))
	if leva:
		var a := alvo(); var s := Vector2(lado(pega, gira)); var ok := cabe(pega, a.x, a.y, gira); var r := Rect2(Vector2(a), s).intersection(Rect2(0, 0, LG, AL))
		if r.has_area(): quadros(r, D.cor("#6f9a5a88" if ok else "#a5362c88")); quadros(r, D.cor("#b8e08a" if ok else "#ff6a50"), false)
		var p := (casa(dedo) - agarra) * Q + Vector2(BORDA, BORDA); figura(pega, p + Vector2(4, 6), gira, Color(0, 0, 0, .4)); figura(pega, p, gira, Color.WHITE)
