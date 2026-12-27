extends Joguinho
## Precisao: tres controles, o sinal foge devagar e tem que ser acompanhado
var v := []; var al_ := []; var ch := 0.0; var s := -1; var fa := 0.0; var zu := 0.0
func _init() -> void: w = 230; h = 126
func ini() -> void: v = [.15, .85, .5]; al_ = [.35 + randf() * .4, .3 + randf() * .4, .2 + randf() * .6]; ch = 0; s = -1; fa = randf() * 9
func X(i: int) -> float: return 150 + i * 26
func demo(q: float) -> Array: return [X(0), passa((q - .2) * 1.6, 96, 44), q > .15 and q < .85]
func baixa(x: float, _y: float) -> void:
	s = -1
	for i in 3:
		if absf(x - X(i)) < 13: s = i
func move(_x: float, _y: float, _dx: float, dy: float) -> void:
	if s >= 0 and not fim: v[s] = clampf(v[s] - dy / 76, 0, 1); Som.chiaR()
func solta(_x: float, _y: float, _t: bool) -> void: s = -1
func alvo() -> Array: var t := Pz.T0 * .34 + fa; return [al_[0] + .07 * sin(t), al_[1] + .045 * sin(t * .73 + 2), al_[2] + .06 * sin(t * .9 + 4)]
func erro() -> float: var a := alvo(); return maxf(maxf(absf(a[0] - v[0]) / .045, absf(a[1] - v[1]) / .075), absf(a[2] - v[2]) / .06)
func passo(dt: float) -> void:
	if fim: fim += dt; return
	var e := erro(); ch = clampf(ch + (dt / 6 if e < 1 else -dt * .05), 0, 1); zu -= dt
	if zu < 0: zu = .09; Som.sinal(e, ch)
	if ch >= 1: fim = .01; Som.toca("voz"); acaba(3, func(): Hist.pista("fita"); Hist.fecha(); Hist.meta(); Hist.fala("Gravador", "\"A lua mostra a ordem. Eles voltam uma lua de cada vez.\" No compartimento da fita tem mais uma foto do mural."))
func onda(x: float, q: Array, t: float) -> float: return sin(x * (.06 + q[0] * .22) + q[2] * TAU + t) * (5 + q[1] * 27)
func des(t: float) -> void:
	placa(230, 126, "#22272a", "#77848a", "#434d52", "#0c0e10"); ret("#0a0d0c", 10, 12, 122, 76); ret("#16211c", 11, 13, 120, 74)
	for i in range(1, 6): ret("#1f2e27", 11 + i * 20, 13, 1, 74)
	for i in range(1, 4): ret("#1f2e27", 11, 13 + i * 18, 120, 1)
	var a := alvo(); var e := 0.0 if fim else erro()
	for x in 120: ret("#4a6a58", 11 + x, clampf(50 + onda(x, a, t * 2) + (D.R(-1.2, 1.2) if e > 3 else 0.0), 14, 85), 1, 2)
	for x in 120: ret("#c8f0a8" if e < 1 else "#e0a84a", 11 + x, clampf(50 + onda(x, a if fim else v, t * 2), 14, 85), 1, 1)
	for i in 14: ret("#7fc46a" if i / 14.0 < ch - .01 or fim else "#1a201e", 12 + i * 8.6, 95, 7, 5)
	for x in [40, 102]:
		disco("#0e1113", x, 112, 9); disco("#59646a", x, 112, 8); disco("#22272a", x, 112, 3); var b := t * (3.0 if fim else .4 + ch * 2)
		for i in 3: ret("#0e1113", x + cos(b + i * 2.09) * 5 - 1, 112 + sin(b + i * 2.09) * 5 - 1, 2, 2)
	for i in 3:
		var x := X(i); ret("#0a0c0d", x - 2, 24, 4, 84)
		for k in 9: ret("#59646a", x + 6, 28 + k * 9.5, 3 if k % 4 else 5, 1)
		var y: float = 104 - v[i] * 76; ret("#101315", x - 8, y - 5, 17, 12); ret("#d8c79a" if s == i else "#8a9698", x - 8, y - 6, 16, 11); ret("#c2ccce", x - 8, y - 6, 16, 2); ret("#8c2f28", x - 8, y - 1, 16, 1)
	for k in 13: ret("#aab6ba", X(0) - 6 + k, 15 + sin(k * (.8 if k < 6 else 2.1)) * 3, 1, 1); ret("#aab6ba", X(1) - 6 + k, 15 + sin(k * 1.1) * (1 if k < 6 else 5), 1, 1)
	for k in 9: ret("#aab6ba", X(2) - 4 + k, 15, 1, 1)
	for k in 3:
		for q in [-1, 1]: ret("#aab6ba", X(2) - 5 + k, 15 + q * k, 1, 1); ret("#aab6ba", X(2) + 5 - k, 15 + q * k, 1, 1)
