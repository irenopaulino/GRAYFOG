# GRAYFOG

Dois jogos de navegador em pixel art, em português, feitos em HTML, canvas 2D e JavaScript puro. Sem biblioteca e sem instalação: abra o `index.html` de cada pasta.

| Pasta | O que é | Estado |
|---|---|---|
| `todas-as-direcoes/` | Câmera inclinada com perspectiva. O detetive anda, corre e mira em qualquer direção contra ondas de zumbis | Teste de combate, uma arena só |
| `cabana-2.5d/` | Visto de lado com profundidade. Estrada na mata e cabana de três andares para explorar, com pistas e uma porta trancada | Jogável do começo ao fim |

## História

Um detetive assume o condado de Grey Fog, em Oregon, nos anos 90, porque o anterior foi assassinado. Quando ele chega, os mortos começam a voltar à vida. A cabana era do detetive morto.

## Como editar

Cada pasta tem:

- `codigo/jogo.js`: o jogo inteiro (som, controles, mundo, zumbis, desenho). **É aqui que se mexe.**
- `codigo/dados.js`: medidas das folhas de animação e lista de imagens.
- `codigo/pagina.html`: tela, botões e estilo.
- `imagens/`: os desenhos em PNG.
- `montar.py`: junta tudo em um `index.html` só.

Depois de mudar qualquer coisa: `python3 montar.py`. Não edite o `index.html` direto, porque ele é refeito a cada vez.

`geradores/` guarda os scripts em Python e Blender (bpy) que criaram os desenhos. Servem de consulta: dependem dos modelos do MakeHuman e de arquivos que não estão aqui, então não rodam sozinhos.

## todas-as-direcoes: como funciona

- Tela com 240 pontos de altura. Câmera a 20 graus, com perspectiva: quem se afasta diminui, quem se aproxima cresce.
- `proj(x, z)` leva do chão para a tela e devolve também a escala. Tudo que aparece passa por ela.
- `CICLO` diz quantas unidades o corpo anda em um ciclo de passos. Mudar a velocidade sem respeitar esse valor faz o pé escorregar.
- `heroi`, `zumbi`, `laser`, `atira`, `fere`, `solta` (ondas), `piso`, `desenha`.
- No navegador, `window.__jogo` expõe o estado para testes.

## cabana-2.5d: como funciona

- Tela com 360 pontos de altura. 42 pontos = 1 metro. O detetive tem cerca de 76 pontos.
- A casa: `ANDAR` (salas, paredes e móveis que barram), `PTS` (o que dá para examinar), `ESC` (escadas). As posições são em metros.
- Solução: duas metades de foto (quarto e porão), chave na lareira da sala, escritório no andar de cima.

## Regras do projeto

- Pixel art com cor lisa e poucos tons por material. Nada de textura com chuvisco e nada de cara de 3D com filtro.
- Escala e perspectiva certas: porta de 2,10 m, e ninguém correndo parado.
- O tiro só sai no botão. A mira é com laser, arrastando o dedo ou no analógico.
- PC e celular, tela cheia, sem cortar a imagem.
- Mesma fonte em tudo: Courier Prime, embutida na página (licença livre em `fonte-dos-textos/`).
