extends Node
## tira uma foto por comodo
func _ready() -> void: roda()
func espera(s: float) -> void: await get_tree().create_timer(s).timeout
func tira(n: String) -> void: await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("res://../fotos/%s.png" % n)
func roda() -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path("res://../fotos")); await espera(1); await tira("abre"); UI.abreU = -1e9; UI.proxAbre(); await espera(2.5); await tira("abre2"); UI.abreN = 3; UI.abreU = -1e9; UI.proxAbre(); await espera(1.5); await tira("kit"); Hist.f = {}; Hist.apagaSalvo(); Hist.casa(); Hist.fecha()
	Hist.luz = true
	for k in ["sala", "corredor", "quarto", "cozinha", "porao", "escritorio"]:
		Hist.entra(k); Luta.h.x = 200; Luta.h.d = 1; Luta.poe(330, 170); await espera(.7); await tira(k)
	get_tree().quit()
