extends Joguinho
## Precisao: girar devagar, a agulha sobe perto do ponto; parar e voltar no lugar certo
const X := 70.0; const Y := 64.0
var a := 0.0; var gs := []; var n := 0; var ex := 0.0; var err := 0.0; var ag := 0.0
func _init() -> void: w = 190; h = 124
func sorteia(p: float) -> void:
	gs = []; var s := 1
	for i in 4: p += s * (17 + randi() % 19); gs.append(p); s = -s
func ini() -> void: a = 0; sorteia(0); n = 0; ex = 0; err = 0; ag = 0
func demo(q: float) -> Array: var u := -2.4 + passa((q - .15) * 1.5, 0, 2.2); return [70 + cos(u) * 34, 64 + sin(u) * 34, q > .1 and q < .85]
func move(x: float, y: float, dx: float, dy: float) -> void:
	if fim or H2(x - X, y - Y) < 7: return
	gira(wrapf(atan2(y - Y, x - X) - atan2(y - dy - Y, x - dx - X), -PI, PI) / TAU * 60)
func gira(d: float) -> void:
	if fim: return
	var s := -1 if n % 2 else 1; var o := a; d = clampf(d, -3, 3); a += d
	if floori(o) != floori(a): Som.risco(perto())
	if (a - ex) * s > 0: ex = a
	var q: float = gs[n]
	if (ex - a) * s > 1.6:
		if absf(ex - q) <= 1.15:
			n += 1; Som.toca("pino")
			if n >= 4: fim = .01; Som.toca("abreTranca"); acaba(1.5, func(): Hist.pista("foto2"); Hist.fecha(); Hist.fala("Cofre", "A outra metade da foto.")); return
			ex = a
		elif (ex - a) * s > 5: refaz()
	if n < 4 and (ex - q) * s > 7: refaz()
func refaz() -> void:
	if n or absf(ex) > 8: Som.toca("trava"); err = .4
	n = 0; sorteia(a); ex = a
func perto() -> float: return maxf(0, 1 - absf(a - gs[mini(3, n)]) / 7)
func passo(dt: float) -> void:
	if fim: fim += dt
	err = maxf(0, err - dt); var q := 0.0 if fim else perto(); ag += (q * q + randf() * .05 - ag) * minf(1, dt * 14)
	if Luta.T.get(KEY_RIGHT, false): gira(dt * 8)
	if Luta.T.get(KEY_LEFT, false): gira(-dt * 8)
func des(t: float) -> void:
	placa(190, 124, "#2a3034", "#8a9698", "#4a5458", "#101315"); disco("#14181a", X + 1, Y + 2, 46); disco("#59646a", X, Y, 45); disco("#20262a", X, Y, 43); var b := a / 60 * TAU
	for i in 60: var u := b + i * TAU / 60 - PI / 2; var l := 3 if i % 5 else 6 if i % 15 else 8; reta("#8a9698" if i % 5 else "#e4ddc4", X + cos(u) * (42 - l), Y + sin(u) * (42 - l), X + cos(u) * 41, Y + sin(u) * 41, 1)
	disco("#77848a", X, Y, 24); disco("#aab6ba", X - 1, Y - 1, 22); disco("#6a767c", X, Y, 20)
	for i in 12: var u := b + i * TAU / 12; ret("#3b4246", X + cos(u) * 22 - 1, Y + sin(u) * 22 - 1, 2, 2)
	reta("#20262a", X, Y, X + cos(b - PI / 2) * 17, Y + sin(b - PI / 2) * 17, 3); disco("#c2ccce", X, Y, 4)
	for i in 5: ret("#d0402f", X - 4 + i, Y - 50 + i, 9 - 2 * i, 1)
	ret("#0e1113", 128, 14, 52, 44); ret("#c4bb9e", 130, 16, 48, 40); ret("#dcd4b8", 130, 16, 48, 2)
	for i in 11: var u := (-1 + i * .2) * .95; reta("#b8332a" if i > 8 else "#4a4436", 154 + sin(u) * 28, 52 - cos(u) * 28, 154 + sin(u) * 32, 52 - cos(u) * 32, 2 if i > 8 else 1)
	var v := (-1 + ag * 2) * .95; reta("#7a1f1a", 154, 52, 154 + sin(v) * 27, 52 - cos(v) * 27); disco("#20262a", 154, 52, 3); var s := -1 if n % 2 else 1
	if not fim:
		for i in 22:
			var u := -PI / 2 + s * (-.9 + i * .085); ret("#fff0b8" if int(t * 18) % 22 == i else "#c8963a", 154 + cos(u) * 13, 80 + sin(u) * 13, 2, 2)
			if i == 21:
				for k in range(-3, 4): ret("#c8963a", 154 + cos(u) * 13 + (3 - absi(k) if s > 0 else absi(k) - 3), 80 + sin(u) * 13 + k, 1, 1)
	for i in 4: ret("#0e1113", 130 + i * 12, 102, 10, 10); ret("#b8332a" if err > 0 else "#7fc46a" if i < n else "#39423e", 132 + i * 12, 104, 6, 6)
