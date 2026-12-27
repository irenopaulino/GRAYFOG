class_name Joguinho extends Traco
## Base de todo jogo dentro do jogo. Um arquivo por jogo na pasta jogos/
var w := 200; var h := 120; var esc := 4
var bt: Array = []            # botoes extras: [icone, nome, funcao]
var fim := 0.0
func ini() -> void: pass
func baixa(_x: float, _y: float) -> void: pass
func move(_x: float, _y: float, _dx: float, _dy: float) -> void: pass
func solta(_x: float, _y: float, _toque: bool) -> void: pass
func passo(_dt: float) -> void: pass
func des(_t: float) -> void: pass
func demo(_q: float) -> Array: return []   # [x, y, dedo apertado]: a mao que mostra o gesto
func passa(q: float, a: float, b: float) -> float: return a + (b - a) * clampf(q, 0, 1)
func acaba(s: float, fn: Callable) -> void: Pz.depois(s, fn)
func H2(a: float, b: float) -> float: return sqrt(a * a + b * b)
