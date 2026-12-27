extends Node
## Comodos, pistas, objetivo, falas e salvamento.
const ARQ := "user://grayfog.json"
# e/d: comodo do lado. dj: deslocamento da janela pintada. ja: luz da janela. lp: lampadas [x,y,altura,raio,forca]
const CASA := {
	"sala": {nome = "Sala", d = "corredor", dj = 0, ja = [154, 112], lp = [[205, 122, 12, 58, 1.25]], sempre = true},
	"corredor": {nome = "Corredor", e = "sala", d = "cozinha", ja = [22, 150], lp = []},
	"quarto": {nome = "Quarto", e = "corredor", vx = 2.47, dj = 183, ja = [276, 112], lp = [[196, 118, 12, 58, 1.2]]},
	"cozinha": {nome = "Cozinha", e = "corredor", dj = 46, ja = [184, 112], lp = []},
	"kit": {nome = "Casa", dj = 150, ja = [252, 112], lp = [[214, 118, 20, 110, 1.25], [374, 118, 12, 70, 1.1]], sempre = true},
	"beira": {nome = "Lago Negro", ja = [392, 100], lp = [[210, 140, 30, 135, 2.0]], sempre = true, lago = true},
	"porao": {nome = "Porão", ja = [98, 70], lp = [[237, 64, 30, 95, 1.5]]},
	"escritorio": {nome = "Escritório", e = "corredor", vx = 6.82, dj = -40, ja = [127, 112], lp = [[272, 118, 14, 66, 1.3]]}}
const PISTAS := {
	bilhete = "Bilhete no casaco dele: \"O relógio guarda o que abre o chão.\"",
	posto = "Depoimento do frentista: a moça saiu do posto sozinha, a pé, na direção da ponte.",
	ponte = "Recado na geladeira: o carro dela ficou na ponte. Ela sumiu na neblina.",
	foto1 = "Metade de uma foto rasgada.",
	foto2 = "A outra metade da foto.",
	fita = "Fita do detetive: eles voltam uma lua de cada vez.",
	mural = "Os mortos saíram todos do mesmo cemitério."}
# pontos de investigar. X na regua do comodo; py: altura da luzinha; porta: a luzinha nunca apaga
const PTS := {
	"sala": [["casaco", .95, "Ver casaco"], ["janela", 2.6, "Ver janela"], ["lampiao", 3.95, "Ver lampião"], ["relogio", 4.7, "Ver relógio"], ["lareira", 5.35, "Ver lareira"], ["estante", 7.3, "Ver estante"], ["sair", 3.1, "Sair da cabana", {y = 200}]],
	"corredor": [["caixas", .8, "Ver caixas"], ["pq", 2.47, "Entrar no quarto", {porta = 1}], ["tel", 4.45, "Ver telefone"], ["pe", 6.82, "Abrir escritório", {porta = 1}], ["cabide", 8.3, "Ver cabide"]],
	"quarto": [["cama", 2.0, "Ver cama"], ["foto1", 3.9, "Ver porta-retrato"], ["calend", 4.6, "Ver calendário"], ["roupa", 7.7, "Ver guarda-roupa"]],
	"cozinha": [["pia", 2.6, "Ver armário da pia"], ["alca", 4.1, "Abrir alçapão", {porta = 1, py = 250}], ["fogao", 5.5, "Ver fogão"], ["gelo", 6.8, "Ver geladeira"], ["armario", 8.35, "Ver armário"]],
	"porao": [["sobe", 1.35, "Subir escada", {porta = 1}], ["foto2", 3.6, "Ver cofre"], ["forca", 5.7, "Ver caixa de força"], ["pote", 7.1, "Ver prateleira"]],
	"escritorio": [["ejan", 1.9, "Ver janela"], ["maq", 4.35, "Ver relatório"], ["mural", 4.9, "Ver mural"], ["fitaP", 5.45, "Ver gravador"], ["arq", 6.95, "Ver arquivo"], ["elivro", 8.25, "Ver estante"]]}
# a kitnet do Fischer usa a posicao em pontos da pintura
const PTAB := [["ab_disco", 142, "Ver toca-disco", {py = 122}], ["ab_dip", 296, "Ver diploma", {py = 74}], ["ab_sofa", 230, "Ver sofá", {py = 150}], ["ab_tel", 307, "Ver telefone", {py = 138}], ["ab_tv", 373, "Ver TV", {py = 151}], ["ab_bar", 447, "Ver bebidas", {py = 124}], ["ab_fogao", 561, "Fritar um ovo", {py = 124}], ["ab_gelo", 602, "Ver geladeira", {py = 100}]]
# no lago cada ponto tem lugar no mundo 3D; a posicao na tela vem da camera
const PLAG := [["lg_corpo", Vector2(456, 220), "Ver o corpo"], ["lg_bolsa", Vector2(541, 216), "Abrir a bolsa"], ["lg_sapato", Vector2(364, 232), "Ver sapato"], ["lg_agua", Vector2(604, 178), "Ver o lago"], ["lg_carro", Vector2(172, 146), "Entrar no carro", {porta = 1}]]
var pontos := {}
var k := "sala"
var f := {}
var luz := false
var fim := 0
var vem = null                # [comodo, quantos, lado]
var pos := [300.0, 170.0, -1]
var dep := Callable()         # o que acontece ao fechar a tela aberta
var nova := false
var lendo := ""               # "", fala, pz, cad, abre, fim
var leT := 0.0
var tr = null
var foco = null
var obj := ""
var AB := false               # abertura na casa do Fischer
var abDepois := false
var guardaZ := {}

func _init() -> void:
	for q in PTS: pontos[q] = PTS[q].map(func(p): return ponto(p, p[1]))
	pontos["beira"] = PLAG.map(func(p): var o := ponto([p[0], 4.7, p[2]] + p.slice(3), 4.7); o.w = p[1]; return o)
	pontos["kit"] = PTAB.map(func(p): return ponto(p, 4.7 + (p[1] / 1.5 - 235.0) / 41.0))
func lago() -> bool: return k == "beira"
func ponto(p: Array, X: float) -> Dictionary:
	var o := {k = p[0], X = X, nome = p[2], y = 0, py = 136, porta = 0}
	if p.size() > 3: o.merge(p[3], true)
	return o

func tem(n: String) -> bool: return f.has(n)
func acha(n: String) -> void: f[n] = 1
func pista(n: String) -> void:
	if not tem(n): acha(n); nova = true
func balas(n: String, q: int) -> String:
	acha(n); Luta.h.res += q; Som.toca("pega"); return D.t("%d balas de pistola.") % q
func cart(q: int) -> String: Luta.h.rc += q; return D.t("%d cartuchos de escopeta.") % q
func ganhaEsc() -> void: acha("esc"); Luta.h.pc = Luta.TUBO; Luta.h.rc += 10
func engs() -> int: return int(tem("e1")) + int(tem("e2")) + int(tem("e3"))
func pts() -> Array: return pontos[k]
func solto() -> bool: return lendo == "pz" and Pz.nome == "gazua"
func larga() -> void:
	if solto(): fecha()
func depois(s: float, fn: Callable) -> void: get_tree().create_timer(s).timeout.connect(fn)

func usa() -> void:
	Luta.toca1()
	if lendo != "":
		if lendo == "fala" and D.agora() - leT > 250: fecha()
		return
	if foco == null or tr != null: return
	var p: Dictionary = foco
	acha("v_" + p.k)
	var s := examina(p.k)
	if s != "":
		var n := D.t(p.nome); n = n.substr(n.find(" ") + 1); fala(n[0].to_upper() + n.substr(1), s)

## devolve o texto; vazio quando a acao ja abriu alguma coisa
func examina(q: String) -> String:
	match q:
		"casaco":
			pista("bilhete")
			if tem("e1"): return "O bolso está vazio."
			acha("e1"); Som.toca("pega"); meta()
			return "No bolso do sobretudo tem uma engrenagem de latão e um bilhete: \"O relógio guarda o que abre o chão.\""
		"janela": return "Neblina e abetos. A estrada já sumiu."
		"lampiao": return "O lampião está aceso, e quase cheio de querosene. Alguém esteve aqui há pouco."
		"relogio":
			if tem("chaveA"): return "Voltou a andar. O fundo está vazio."
			var n := 3 - engs(); abre("relogio")
			if n: dep = fala.bind("Relógio", D.t("Assim ele não anda. Faltam %d engrenagens. Devem estar pela casa.") % n if n > 1 else "Assim ele não anda. Falta uma engrenagem. Deve estar pela casa.")
		"lareira":
			if tem("chaveE"): return "O buraco atrás da pedra está vazio."
			if tem("montada"): abre("pedras")
			elif tem("foto1") and tem("foto2"): abre("foto")
			else: return "É a lareira da foto. Falta a outra metade." if tem("foto1") or tem("foto2") else "Cinza fria. As pedras parecem firmes."
		"estante": return "Livros de lei, de caça e de botânica. Todos com pó."
		"sair":
			if fim: vence()
			else: fala("Porta da frente", "Ainda não. Preciso saber no que ele trabalhava.")
		"caixas": return "Jornais velhos. Em todos ele recortou a página dos óbitos."
		"pq": vai("quarto", "e")
		"tel": return "Mudo. O fio foi cortado com faca."
		"pe":
			if tem("aberta"): vai("escritorio", "e")
			elif tem("chaveE"):
				acha("aberta"); Som.toca("ferrolho"); meta(); fala("Escritório", "A chave serviu. A porta está aberta.")
			else: Som.toca("seco"); fala("Escritório", "Trancado. Ele deve ter escondido a chave em casa.")
		"cabide": return "Uma capa e um guarda-chuva. Secos. Ninguém saiu com eles naquela noite."
		"cama":
			if tem("e2"): return "A cama está feita. Não tem mais nada."
			acha("e2"); Som.toca("pega"); pista("posto"); zumbi1(); meta()
			return "Debaixo do travesseiro tem uma engrenagem, enrolada num depoimento: \"A moça saiu do posto sozinha, a pé, na direção da ponte.\""
		"foto1":
			if tem("foto1"): return "O porta-retrato está vazio."
			pista("foto1"); Som.toca("pega"); zumbi1(); meta()
			return "Atrás do vidro tem metade de uma foto rasgada. Mostra uma lareira de pedra. Falta a outra metade."
		"calend": return "Um dia circulado de vermelho. Foi a noite em que a moça sumiu."
		"roupa": return "Só cabides." if tem("roupa") else pegaRoupa()
		"pia":
			if tem("pia"): return "Só panos velhos."
			acha("e3"); meta(); return D.t("Atrás dos panos tem uma engrenagem grande e ") + balas("pia", 6)
		"alca":
			if tem("alcap"): vai("porao", "c")
			elif tem("chaveA"): abre("gazua")
			else: Som.toca("seco"); fala("Alçapão", "Trancado. Preciso de alguma coisa para abrir a fechadura.")
		"fogao": return "Frio. A chaleira ainda tem água."
		"gelo": pista("ponte"); return "Um recado preso na porta: \"O carro dela ficou na ponte. Quem viu jura que ela andou para dentro da neblina.\""
		"armario":
			if tem("armario"): return "Latas vazias."
			if Luta.h.hp >= 6: return "Tem uma caixa de curativos. Não preciso agora."
			acha("armario"); Luta.h.hp = mini(6, Luta.h.hp + 4); Som.toca("cura"); return "Uma caixa de curativos. Você recuperou vida."
		"sobe": vai("cozinha", "a")
		"foto2":
			if tem("foto2"): return "Aberto e vazio."
			if luz: abre("cofre")
			else: Som.toca("seco"); fala("Cofre", "Tem um cofre pequeno na bancada. Está escuro demais para abrir. A caixa de força fica ao lado.")
		"forca":
			if luz: return "Ligada."
			abre("forca")
		"pote": return "Conservas. Algumas já estouraram." if tem("pote") else D.t("Atrás das conservas, ") + balas("pote", 6) + D.t(" E mais ") + cart(4)
		"ejan": return "O trinco está quebrado por fora. Foi por aqui que entraram."
		"maq": return "Uma folha pela metade na máquina: \"Eu mesmo vi o Sr. Dale ser enterrado. Ontem ele estava parado na minha janela.\""
		"mural":
			if tem("mural"): return "Todos do mesmo cemitério."
			abre("mural")
		"fitaP":
			if tem("fita"): return "A fita acabou."
			if luz: abre("fita")
			else: Som.toca("seco"); fala("Gravador", "Sem energia. A caixa de força deve ficar no porão.")
		"arq": return "Pastas de óbitos." if tem("arq") else D.t("Atrás das pastas, ") + balas("arq", 10) + D.t(" E mais ") + cart(5)
		"elivro": return "Livros sobre enterros, venenos e sono. Muitas páginas marcadas."
		"ab_disco": return "O lado B está gasto. É o lado de quem bebe sozinho."
		"ab_dip": return "Homicídios, norte da Califórnia. Devia ter saído da parede no dia em que me demitiram."
		"ab_sofa": return "Tem uma cama no anúncio do aluguel. O anúncio mentiu."
		"ab_tel" when tem("toca"):
			f.erase("toca"); Som.toca("gancho")
			dep = func():
				dep = func():
					dep = func():
						dep = func(): tr = {t = 0.0, ok = false, fn = func(): beira(true)}
						fala("Fischer", "Eu nem perguntei do que ela morreu.")
					fala("Voz no telefone", "Foi afogamento, detetive. É só vir e assinar.")
				fala("Fischer", "São duas da manhã. Quem vai nadar a essa hora?")
			fala("Voz no telefone", "Mark Fischer? Encontraram um corpo boiando no lago.")
		"ab_tel": return "Mudo por enquanto. De madrugada, telefone só toca por causa de gente morta."
		"ab_tv": return "Um homem vendendo faca que corta sapato. Deixo ligada pela companhia."
		"ab_bar": return "Café da manhã, almoço e jantar."
		"ab_fogao" when tem("toca"): return "O telefone primeiro."
		"ab_fogao": Pz.J.ovo.novo = true; abre("ovo")
		"lg_corpo":
			dep = func():
				dep = func(): fala("Fischer", "Quem ligou já sabia a resposta antes de eu chegar. Isso me incomoda mais do que o corpo.")
				fala("O corpo", "Marca roxa no pescoço e no rosto. Afogamento com hematoma? A água não bate em ninguém.")
			acha("lg1"); obj = "Vá até a casa do antigo investigador" if tem("lg2") else "Descubra quem ela era"; return "Me falaram em afogamento. Duvido. Ninguém vem nadar aqui às duas da manhã."
		"lg_bolsa":
			if not tem("lg1"): return "Primeiro ela. Depois as coisas dela."
			dep = func(): acha("lg2"); obj = "Vá até a casa do antigo investigador"; fala("Papel dobrado", "Um nome e um número. É o investigador que eu vim substituir. O que ele queria com ela?")
			return "Batom, dinheiro trocado e recibo de motel por hora. Já sei do que ela vivia."
		"lg_sapato": return "Um só. O outro não está na margem. Ela não chegou aqui andando."
		"lg_agua": return "Lisa e gelada. Ela estava boiando quando acharam. Quem acharia, no escuro?"
		"lg_carro":
			if not tem("lg2"): return "Ainda não. Não vim até aqui para assinar embaixo do que me disseram."
			vaiCasa()
		"ab_gelo": return "Ovos, gelo e mostarda. Um bilhete do senhorio que eu finjo não ter visto."
	return ""

func pegaRoupa() -> String:
	var s := D.t("Dentro de uma caixa de sapato, ") + balas("roupa", 8)
	if tem("esc"): return s + D.t(" E mais ") + cart(6)
	ganhaEsc(); dep = func(): UI.dica("Abra a MALETA para trocar de arma", 6)
	return D.t("Encostada atrás dos casacos, uma escopeta de bombear, carregada. ") + s + D.t(" E mais 10 cartuchos.")

func meta() -> void:
	if AB: return
	var E := engs()
	if fim: obj = "Saia pela porta da frente, na sala"
	elif tem("aberta"): obj = ("Complete o mural" if tem("fita") else "Ouça o gravador") if luz else "Ligue a energia no porão"
	elif tem("chaveE"): obj = "Abra o escritório"
	elif tem("montada") or tem("foto1") and tem("foto2"): obj = "Volte à lareira da sala"
	elif tem("alcap"): obj = "Procure a outra metade da foto" if tem("foto2") else "Abra o cofre do porão" if luz else "Ligue a energia no porão"
	elif tem("chaveA"): obj = "Abra o alçapão da cozinha"
	elif E == 3: obj = "Conserte o relógio da sala"
	elif E: obj = "Procure as engrenagens do relógio"
	else: obj = "Entre no escritório do detetive"
	var L := []
	if not tem("chaveA"):
		for i in E: L.append("eng")
	elif not tem("alcap"): L.append("gazua")
	if not tem("chaveE"):
		if tem("foto1") and tem("foto2"): L.append("foto")
		elif tem("foto1") or tem("foto2"): L.append("meia")
	elif not tem("aberta"): L.append("chave")
	UI.itens(L)

func zumbi1() -> void:
	if not tem("z1"): acha("z1"); vem = ["corredor", 1, 1]
func fala(t: String, s: String) -> void:
	lendo = "fala"; leT = D.agora(); UI.fala(t, s); Luta.solta()
func abre(n: String) -> void:
	lendo = "pz"; leT = D.agora(); Luta.solta(); Pz.abre(n)
func fecha() -> void:
	lendo = ""; Pz.fecha(); UI.fecha(); Luta.solta()
	if dep.is_valid():
		var d := dep; dep = Callable(); d.call()
	meta(); salva()
	if AB and abDepois and lendo == "": abDepois = false; acha("toca"); tocaT = 0.0; obj = "Atenda o telefone"

# ---------- troca de comodo
func vai(q: String, l: String) -> void:
	if tr != null: return
	Som.toca("porta")
	tr = {t = 0.0, ok = false, fn = func():
		entra(q); var h = Luta.h
		if l == "e": h.x = 62; h.d = 1
		if l == "c": h.x = D.mX(1.35) + 22; h.y = 150; h.d = 1
		if l == "a": h.x = D.mX(4.1); h.y = 150; h.d = 1
		pos = [h.x, h.y, h.d]; evento()}
func vai2(q: String, l: String) -> void:
	if tr != null: return
	Som.toca("porta")
	tr = {t = 0.0, ok = false, fn = func():
		var de := k; entra(q); var h = Luta.h
		if l == "d": h.x = 62; h.d = 1
		elif q == "corredor" and CASA[de].has("vx"): h.x = D.mX(CASA[de].vx); h.y = 142; h.d = 1
		else: h.x = 408; h.d = -1
		pos = [h.x, h.y, h.d]; evento()}
func entra(q: String) -> void:
	guardaZ[k] = Luta.zs
	for z in Luta.zs: z.B.visible = false; z.S.visible = false
	k = q; Luta.zs = guardaZ.get(q, []); Luta.part.clear()
	for z in Luta.zs: z.B.visible = true; z.S.visible = true
	Mundo.troca(q); var h = Luta.h
	h.st = "par"; h.y = 162; Luta.modo(""); Luta.corre = false; UI.aviso(CASA[q].nome)
func evento() -> void:
	if vem != null and vem[0] == k:
		var v: Array = vem; vem = null
		depois(.9, func():
			if k == v[0]: Luta.brota(v[1], v[2]))
	if k == "porao" and not tem("zp"): acha("zp"); Som.toca("susto"); Luta.poe(330, 150); Luta.poe(372, 176)
	if fim == 1:
		if k == "corredor" and not tem("zf1"): acha("zf1"); depois(.5, func(): Luta.brota(3, 1))
		if k == "sala" and not tem("zf2"): acha("zf2"); Luta.poe(170, 170); Luta.poe(290, 166); Luta.apaga()
	salva()
var tocaT := 0.0   # telefone da casa: toca ate ele atender
func passa(dt: float) -> void:
	if tem("toca") and k == "kit":
		tocaT -= dt
		if tocaT <= 0: tocaT = 4.2; Som.toca("telefone")
	if tr == null: return
	tr.t += dt
	if not tr.ok and tr.t >= .22: tr.ok = true; tr.fn.call()
	if tr == null: return   # a cena nova pode limpar tudo
	if tr.t >= .5: tr = null
func saidas() -> void:
	if AB or tr != null or Luta.h.m == "morre": return
	var C: Dictionary = CASA[k]
	if C.has("d") and Luta.h.x > 428: vai2(C.d, "d")
	elif C.has("e") and Luta.h.x < 44: vai2(C.e, "e")
## o proximo passo: {k = ponto deste comodo} ou {lado = 1 ou -1} quando e para trocar de comodo. {} = explorar
func alvo() -> Dictionary:
	if lago(): return {k = "lg_corpo" if not tem("lg1") else "lg_bolsa" if not tem("lg2") else "lg_carro"}
	if k == "kit" and tem("toca"): return {k = "ab_tel"}
	if k == "kit": return {} if tem("v_ab_fogao") else {k = "ab_fogao"}
	var a := []
	if fim: a = ["sala", "sair"]
	elif tem("aberta"): a = (["escritorio", "mural"] if tem("fita") else ["escritorio", "fitaP"]) if luz else ["porao", "forca"]
	elif tem("chaveE"): a = ["corredor", "pe"]
	elif tem("montada") or tem("foto1") and tem("foto2"): a = ["sala", "lareira"]
	elif tem("alcap"): a = ["quarto", "foto1"] if tem("foto2") else ["porao", "foto2"] if luz else ["porao", "forca"]
	elif tem("chaveA"): a = ["cozinha", "alca"]
	elif engs() == 3: a = ["sala", "relogio"]
	elif engs() == 0 and not tem("v_pe"): a = ["corredor", "pe"]
	else: return {}
	if a[0] == k: return {k = a[1]}
	const LINHA := ["sala", "corredor", "cozinha"]; const DENTRO := {quarto = ["corredor", "pq"], escritorio = ["corredor", "pe"], porao = ["cozinha", "alca"]}
	if k == "porao": return {k = "sobe"}
	if DENTRO.has(k): return {lado = -1}
	var d: String = DENTRO[a[0]][0] if DENTRO.has(a[0]) else a[0]
	return {k = DENTRO[a[0]][1]} if d == k else {lado = 1 if LINHA.find(d) > LINHA.find(k) else -1}
func visto(p: Dictionary) -> bool: return tem("v_" + p.k) and not p.porta and alvo().get("k", "") != p.k
func procura() -> void:
	foco = null
	var h = Luta.h
	if lendo != "" or tr != null or h.m != "" or Luta.atk >= 0: return
	var m := 24.0; var al: String = alvo().get("k", "")
	for p in pts():
		var q: float = absf(h.x - D.mX(p.X)) + maxf(0, p.y - 6 - h.y if p.y else h.y - 176) * .8
		if visto(p): q = q * 1.6 + 2   # o que ja foi visto so aparece bem de perto
		elif p.k == al: q *= .7
		if q < m: m = q; foco = p

# ---------- salvar
func salva() -> void:
	if AB or lendo == "fim": return
	var V := {}
	for q in guardaZ: V[q] = guardaZ[q].filter(func(z): return z.a != "die").size()
	V[k] = Luta.vivos()
	var a := FileAccess.open(ARQ, FileAccess.WRITE)
	if a: a.store_string(JSON.stringify({k = k, f = f.keys(), luz = luz, fim = fim, vem = vem, res = Luta.h.res, pente = Luta.h.pente, arma = Luta.h.arma, mala = UI.mala.lug, pc = Luta.h.pc, rc = Luta.h.rc, hp = Luta.h.hp, vivos = V}))
func carrega() -> bool:
	if not FileAccess.file_exists(ARQ): return false
	var o = JSON.parse_string(FileAccess.get_file_as_string(ARQ))
	if not (o is Dictionary) or not CASA.has(o.get("k", "")): return false
	f = {}
	for q in o.f: f[q] = 1
	luz = o.luz; fim = int(o.fim); vem = null if o.vem == null else [o.vem[0], int(o.vem[1]), int(o.vem[2])]
	var h = Luta.h
	h.res = int(o.res); h.pente = int(o.pente); h.arma = int(o.get("arma", 0)); h.pc = int(o.get("pc", 0)); h.rc = int(o.get("rc", 0)); UI.mala.lug = {}
	for q in o.get("mala", {}): var l: Array = o.mala[q]; UI.mala.lug[q] = [int(l[0]), int(l[1]), int(l[2])]
	h.hp = maxi(3, int(o.hp)); entra(o.k)
	h.x = D.mX(1.35) + 22 if k == "porao" else 66.0 if CASA[k].has("e") else 300.0
	for q in o.vivos:
		for i in int(o.vivos[q]):
			var z = Luta.novoZ(300 + i * 30, 150 + i * 8, -1, 0)
			if q == k: Luta.zs.append(z)
			else:
				z.B.visible = false; z.S.visible = false
				if not guardaZ.has(q): guardaZ[q] = []
				guardaZ[q].append(z)
	pos = [h.x, h.y, 1]; return true
func apagaSalvo() -> void:
	if FileAccess.file_exists(ARQ): DirAccess.remove_absolute(ProjectSettings.globalize_path(ARQ))
func limpa() -> void:
	for q in guardaZ:
		for z in guardaZ[q]:
			if is_instance_valid(z.B): z.B.queue_free(); z.S.queue_free()
	for z in Luta.zs:
		if is_instance_valid(z.B): z.B.queue_free(); z.S.queue_free()
	guardaZ = {}; Luta.zs = []; f = {}; luz = false; fim = 0; vem = null; dep = Callable(); nova = false; lendo = ""; tr = null; foco = null; AB = false; abDepois = false
	Pz.novos(); Luta.novoHeroi(); UI.mala.lug = {}; Mundo.lava()
func zera() -> void:
	apagaSalvo(); limpa(); UI.fecha(); comecaAb()
func vence() -> void:
	lendo = "fim"; Luta.solta(); Som.toca("fim"); apagaSalvo(); UI.venceu()

# ---------- comeco
func vaiCasa() -> void: tr = {t = 0.0, ok = false, fn = func(): f = {}; apagaSalvo(); casa()}
func beira(ligaram := false) -> void:
	limpa(); AB = true; entra("beira"); Mundo.roupa(false); var h = Luta.h; h.x = 218; h.y = 172; h.d = 1; obj = "Veja o corpo"; UI.itens([])
	fala("Lago Negro", "Já puseram ela no saco. Muita pressa para um afogamento." if ligaram else "Um corpo boiando no lago, disseram. São duas da manhã. Quem vai nadar a essa hora?")
func casa() -> void:
	AB = false; Mundo.roupa(false)
	if not carrega():
		entra("sala"); var h = Luta.h; h.x = 300; h.y = 170; h.d = -1; pos = [300.0, 170.0, -1]
		fala("A cabana", "Era a casa do detetive que eu vim substituir. Preciso saber no que ele trabalhava quando foi morto.")
		dep = func(): UI.dica("Ande com a alavanca. Chegue perto das coisas para examinar" if UI.toque else "WASD anda, Shift corre, E examina, espaço bate, botão direito mira", 7)
	meta()
func comecaAb() -> void:
	AB = true; entra("kit"); Mundo.roupa(true); var h = Luta.h
	h.x = 150; h.y = 164; h.d = 1; obj = "Duas da manhã e nada no estômago"; UI.itens([]); UI.abertura()
