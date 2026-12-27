# Grayfog na Godot

Projeto para a Godot 4.5. Abra `project.godot` e aperte F5.

- `codigo/`: base do jogo (dados, som, história, luta, mundo, telas)
- `jogos/`: um arquivo para cada jogo dentro do jogo
- `luz/`: shaders do micropíxel, lanterna, corpos e sombra
- `testes/`: jogam a fase sozinhos, por exemplo `godot --path . --fixed-fps 60 -- --teste=joga --casa`
- `export_presets.cfg`: navegador, Android e Windows
- `dados/lingua_en.json`: textos em inglês (padrão). O português do código é a chave. Língua nova: crie `dados/lingua_XX.json` e inclua o código em `LINGUAS`, em `codigo/dados.gd`
