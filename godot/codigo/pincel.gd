class_name Pincel extends Node2D
## Folha de desenho livre: cada quadro chama a funcao dada.
var f := Callable()
func _draw() -> void:
	if f.is_valid(): f.call(self)
