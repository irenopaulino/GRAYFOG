# Grayfog, fase 1: a cabana do detetive (versão 43)

`index.html` é o jogo pronto. Link de teste: artefato `3e3ee5df-57bd-4bc2-93e0-f1daf2675640`.

## Refazer o jogo
1. `cd fase-1 && tar xJf dados.tar.xz && mkdir -p nasc/r gf/cabana-2.5d && cp -r ../cabana-2.5d/codigo gf/cabana-2.5d/`
2. `cd nasc && python3 pagina45.py` gera `r/teste45.html`, idêntico ao `index.html`. Precisa de numpy, Pillow e opencv.

## Onde mexer (pasta `nasc/`)
- `pagina45.py`: tela, botões, herói, zumbis e montagem final.
- `fase45.js`: cômodos, pistas, os 8 puzzles (`PAIN`), som, lanterna, ajustes.
- `sala41b.py` (sala) e `comodo41b.py` (outros cômodos): pintura usada hoje. O corredor usa `comodo43.py`.
- `camadas41.py`, `camadas44.py`: geram as imagens de `cam44/`.
- `luz_padrao.py`: padrão de luz para as próximas fases (janela, lâmpada, tapete, sombra). Falta a regra da porta aberta.
- Testes: copie o jogo para `r/teste.html` e rode `node joga2.js pc 1` (pc ou cel, trechos 1 a 3), `a_briga.js`, `morre.js`, `a_dedo.js`, `laser.js`, `parede.js`, `falta.js`.

## Decidido
- Arte da cabana fechada. O jogador ajusta pixel, shader e grão em AJUSTES. O personagem fica de fora dos ajustes.
- Na dúvida entre duas versões, a mais macabra. Cor da luz com origem visível; cada material de uma cor só.
- Primeiro uma imagem para aprovar, depois aplicar. Mudanças só no link de teste.

## Em aberto (proposto, ainda não aprovado)
1. O mundo não parar durante o puzzle: começar pela gazua do alçapão.
2. Cofre com pista na casa (dia circulado no calendário, hora do relógio) em vez de sorteado.
3. Caixa de força resolvida no escuro, só com a lanterna.
