extends Joguinho
## Quebra-cabeca: passar o barbante pelas fotos na ordem da lua
const LUA := [0, .09, .17, .25, .35, .5, .62, .75, .84, .92]
var o := [0, 1]; var err := 0.0; var ps := []; var fg := {}
func _init() -> void:
	w = 236; h = 128; bt = [["volta", "Recomeçar", func():
		if not fim: o = [0, 1]; Som.toca("papel")]]
func ini() -> void:
	o = [0, 1]; err = 0
	if ps.is_empty():
		ps = range(10); ps.shuffle()
		if ps[7] == 9: ps[7] = ps[2]; ps[2] = 9
func onde(k: int) -> Array: var i := ps.find(k); return [6 + i % 5 * 46, 5 + i / 5 * 61 + i % 2 * 5]
func demo(q: float) -> Array: var a := onde(1); var b := onde(3); return [passa((q - .3) * 2.2, a[0] + 20, b[0] + 20), passa((q - .3) * 2.2, a[1] + 26, b[1] + 26), q > .75]
func solta(x: float, y: float, _t: bool) -> void:
	if fim or err > 0: return
	for k in 10:
		var a := onde(k)
		if x < a[0] or x > a[0] + 40 or y < a[1] or y > a[1] + 54: continue
		if k == 6 and not Hist.tem("fita"): Som.toca("trava"); return
		var j := o.find(k)
		if j > 1: o = o.slice(0, j); Som.toca("papel"); return
		if j >= 0: return
		o.append(k); Som.toca("tacha")
		if o.size() == 10:
			if o == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
				fim = .01; Som.toca("mural")
				acaba(2.4, func(): Hist.pista("mural"); Hist.fim = 1; Hist.luz = false; Hist.fecha(); Hist.fala("Mural", "Toda foto foi tirada no mesmo lugar: o cemitério. Preciso sair desta casa."); Hist.dep = Luta.apaga)
			else: err = 1; Som.toca("trava")
		return
func passo(dt: float) -> void:
	if fim: fim += dt
	if err > 0:
		err -= dt
		if err <= 0: o = [0, 1]
func lua(T: Traco, x: int, y: int, r: int, f: float) -> void:
	for j in range(-r, r + 1):
		var q := sqrt(maxf(0, r * r + r * .6 - j * j)); var c := cos(f * TAU)
		for i in range(-int(q), int(q) + 1): T.ret(("#b8b498" if (i * 3 + j * 5) % 7 == 0 else "#e8e2c4") if f > 0 and (i > q * c if f < .5 else i < -q * c) else "#2b3440", x + i, y + j, 1, 1)
func fotos(T: Traco, fita: bool) -> void:
	T.ret("#4a3a28", 0, 0, 236, 128); var GT := ["#8f8672", "#a59a84", "#9a8a78"]; var CB := ["#6d6a62", "#1c1a18", "#8a857a", "#4a453e"]
	for i in 170: T.ret("#5a4832" if i % 2 else "#3c2f20", (i * 73) % 236, (i * 41) % 128, 2, 1)
	for k in 10:
		var q := onde(k); var a: int = q[0]; var b: int = q[1]
		if k == 6 and not fita:
			T.ret("#3a2c1f", a, b, 40, 54)
			for i in range(0, 40, 4): T.ret("#8a7450", a + i, b, 2, 1); T.ret("#8a7450", a + i, b + 53, 2, 1)
			for i in range(0, 54, 4): T.ret("#8a7450", a, b + i, 1, 2); T.ret("#8a7450", a + 39, b + i, 1, 2)
			continue
		T.ret("#241a10", a + 2, b + 2, 40, 54); T.ret("#c9c2ae", a, b, 40, 54); T.ret("#ddd6c2", a, b, 40, 1); T.ret("#141b26", a + 3, b + 3, 34, 45); T.ret("#1b2532", a + 3, b + 26, 34, 8)
		for i in 7: T.ret("#5a6670", a + 5 + (i * 13 + k * 7) % 30, b + 5 + (i * 11 + k * 5) % 18, 1, 1)
		for i in 5:
			var X := a + 4 + (i * 9 + k * 5) % 30
			for j in 5 + (i * 3 + k) % 5: T.ret("#0d1219", X - (j >> 1), b + 27 + j, 1 + (j >> 1) * 2, 1)
		T.ret("#10161c", a + 3, b + 37, 34, 11)
		for i in 3: var X := a + 6 + (i * 12 + k * 3) % 27; T.ret("#59646a", X, b + 37, 4, 5); T.ret("#59646a", X + 1, b + 36, 2, 1)
		lua(T, a + 11 + (k * 7) % 18, b + 13, 7, LUA[k]); var X := a + 13 + (k * 11) % 15; T.ret(GT[k % 3], X - 1, b + 29, 4, 4); T.ret(CB[k % 4], X - 1, b + 28, 4, 2); T.ret("#3a2f2c" if k % 2 else "#2c3640", X - 3, b + 33, 8, 9); T.ret("#23262a", X - 2, b + 42, 2, 5); T.ret("#23262a", X + 2, b + 42, 2, 5); T.ret("#e8e2c4", X, b + 31, 1, 1); T.ret("#e8e2c4", X + 2, b + 31, 1, 1)
func des(_t: float) -> void:
	var fita := Hist.tem("fita"); g.draw_texture(fig(fg, "f" if fita else "s", 236, 128, fotos.bind(fita)), Vector2.ZERO); var c := ("#5a1f1a" if int(err * 9) % 2 else "#d0402f") if err > 0 else "#c23c30"
	for i in range(1, o.size()): var p := onde(o[i - 1]); var n := onde(o[i]); reta("#241a1099", p[0] + 21, p[1] + 3, n[0] + 21, n[1] + 3); reta(c, p[0] + 20, p[1] + 2, n[0] + 20, n[1] + 2)
	for k in o: var a := onde(k); disco("#7a1f1a", a[0] + 20, a[1] + 2, 2); disco("#d0402f", a[0] + 20, a[1] + 1, 1)
