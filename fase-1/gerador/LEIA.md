# Gerador 3D dos cômodos

Cria `r15/c_{comodo}.npz`, que o `comodo43.py` pinta. Motor: Blender (módulo `bpy`), Cycles na CPU.

Dependências usadas: Python 3.13, `bpy` 5.3.1, `OpenEXR` 3.5.5, `numpy`, `opencv-python-headless`, `Pillow`. Não usa textura nem modelo externo.

## Rodar (menos de 40 s por cômodo)
```
cd mod
for l in base ceu lamp; do python3 casa.py quarto 24 $l; done   # r/c_quarto_{base,ceu,lamp}.exr e r/c_quarto.json
cd ../nasc
python3 -c "import camc; camc.faz('quarto')"                    # r15/c_quarto.npz
```
Conferido com o quarto: sai igual ao arquivo original.

## Arquivos
- `mod/cena5.py`: ajudantes (`B` caixa, `cil` cilindro, `malha`, `g` grupo, `L_` cor lisa, luzes). Só o começo do arquivo original, que é a parte usada.
- `mod/casa.py`: casca do cômodo, móveis, câmera e luzes. `base` = dono de cada ponto e cor; `ceu` = luz fria; `lamp` = luz da lâmpada.
- `nasc/camc.py`: reduz para 705x318 e grava `D`, `nomes`, `AL`, `ceu_D/I`, `lamp_D/I`.

## Cômodo novo
Em `casa.py`: `JX` (janela, x em metros), `PF` (portas no fundo), `PE_,PD` (portas dos lados), um bloco `if Q=='nome'` com os móveis, a posição da lâmpada em `LUZ=='lamp'` e, sem janela, a fonte fria em `LUZ=='ceu'`. Sala de 9,4 x 4,2 x 3,1 m; x para a direita, d da parede do fundo para a frente, z para cima. O nome dado em `g()` escolhe o material na pintura.

Em `comodo43.py`: `JX`, `CFG`, `LAMPADA` (em pontos da tela), `FRIA` se não tiver janela, as cores do tapete e os objetos pequenos desenhados à mão.
