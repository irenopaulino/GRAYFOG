# Arte 3D do lago, da paleta e do Fischer

Os scripts esperam o jogo em `gd/jogo` ao lado destas pastas (aqui no repositorio ele e a pasta `godot/`).

- `l3/`: cena do lago. `esq.py 2 16 e3/a.png` e `esq.py 3 1 e3/ids.png ids` fazem o 3D; depois `cp m0.png mascara.png` e `refiltro.py` gera lago.png, lago_b.png, lago_f.png e mascara.png
- `cara/f2/`: cabeca do Fischer. `c3.py` e o modelo, `rosto3d.py` o filtro, `troca.py` coloca em todas as poses
- `paleta/`: `paleta.py` define as cores e `pele.py` acrescenta os tons do Fischer (rodar por ultimo)
- `carro/`, `kitnet/`: Mustang e casa do Fischer
- `gd/`: comandos de teste e exportacao
- `historia_lago.md`: historia e regras de arte
