![Prince of Persia 2 em português do Brasil](imagens/topo.png)

*Prince of Persia 2* de Super Nintendo, com textos traduzidos e as cenas da história dubladas em português do Brasil.

**Tradução e dublagem por [@GuhClemente](https://youtube.com/@GuhClemente)**

**Discord:** [Guh and Friends](https://discord.gg/rUDHaXDTPD), para falar das traduções, e [Karamelo Emu](https://discord.gg/tXKCvvybWq), para o emulador.

## Baixar

| O que é | Download | Tamanho |
|---|---|---|
| **Patch para emulador e MiSTer FPGA** | [Prince2_SNES_PTBR.zip](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/releases/latest/download/Prince2_SNES_PTBR.zip) | 6,4 MB |
| Tutorial completo, com os scripts | [Tutorial_Prince2_SNES.zip](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/releases/latest/download/Tutorial_Prince2_SNES.zip) | 0,7 MB |
| Tutorial em PDF | [Tutorial_Prince2_SNES.pdf](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/releases/latest/download/Tutorial_Prince2_SNES.pdf) | 0,5 MB |
| Vídeo com as cenas em português | [Video_Prince2_SNES.mp4](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/releases/latest/download/Video_Prince2_SNES.mp4) | 9,5 MB |

[Ver todas as versões](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/releases)

> **O jogo não vem junto.** Você precisa da sua própria cópia, versão americana (USA), em inglês e sem modificação. O patch cria uma versão em português e não altera o seu original.

## Qual versão do jogo usar

| | |
|---|---|
| **Console** | Super Nintendo (SNES) |
| **Versão** | **Americana (USA)**, em inglês. A europeia e a japonesa (Super Famicom) não servem |
| **Formato** | `.sfc`, `.smc` ou `.zip`; a ROM tem 2.097.152 bytes |
| **MD5** | `8eb86c3a88c4faa2cb17e53854f665e2` |
| **SHA-1** | `5a56447af32aaeaa919d2bd22394a515dfcfa6de` |

Você não precisa conferir na mão: o `Montar.bat` confere a ROM antes de começar e avisa se for outra versão.

Os códigos são da ROM em `.sfc`. Um `.smc` com 512 bytes a mais no começo tem outro código, mas também funciona: o programa ignora essa parte.

| ![](imagens/tela1.png) | ![](imagens/tela2.png) | ![](imagens/tela3.png) |
|---|---|---|

[Ver o vídeo](videos/demonstracao.mp4) (2min14)

## O que foi feito

- 20 falas em 5 cenas, com narrador, Príncipe, Princesa e o falso Príncipe
- Telas de abertura, menu, opções e senha
- Avisos durante o jogo e entre as fases
- Final e créditos

O logotipo do título ficou como no original.

## Como instalar

1. Baixe o [patch](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/releases/latest/download/Prince2_SNES_PTBR.zip) e extraia o zip numa pasta.
2. No Windows, arraste o seu jogo (`.sfc`, `.smc` ou `.zip`) para cima de `Montar.bat`.
3. No Linux e no macOS, use `python3 dados/monta.py seu_jogo.sfc`.
4. Copie a **pasta inteira** que foi criada para o emulador ou, no MiSTer FPGA, para `games/SNES`.
5. Abra o arquivo `.sfc`.

As vozes usam o MSU-1. Elas só tocam se todos os arquivos ficarem juntos e com o mesmo nome, num emulador ou aparelho que aceite MSU-1. Sem isso, o jogo funciona só com os textos.

Se aparecer que não é a versão certa do jogo, a sua cópia é diferente da usada na tradução. Nada é alterado.

## O que já foi testado

- **No emulador:** abertura, todas as cenas, menus, começo das 13 fases, final e créditos.
- **No MiSTer FPGA:** abertura, as 5 cenas, as 20 falas, menu, começo da primeira fase e parte dos créditos.
- **Falta:** jogar todas as fases até o fim.

Encontrou um erro? [Conte aqui](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/issues), de preferência com uma foto da tela.

## Aprenda a traduzir

O tutorial é de nível avançado: acentos num jogo sem espaço para eles, imagens comprimidas e palavras feitas de desenho, com os scripts de textos e telas.

- [Ler o tutorial](tutorial/Tutorial.md)
- [Baixar em PDF](tutorial/Tutorial.pdf)
- [Baixar tutorial e scripts](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/releases/latest/download/Tutorial_Prince2_SNES.zip)

## Outros jogos da série

- [Prince of Persia, de Super Nintendo](https://github.com/GuhClemente/Prince-of-Persia-SNES-PTBR)
- [Prince of Persia 2, de MS-DOS](https://github.com/GuhClemente/Prince-of-Persia-2-DOS-PTBR)

## Créditos e avisos

- Tradução e dublagem: [@GuhClemente](https://youtube.com/@GuhClemente)
- As vozes em português foram feitas com inteligência artificial.
- **Esquecemos de alguém?** Se você ajudou e seu nome não está aqui, fale com a gente no [Discord](https://discord.gg/rUDHaXDTPD) ou [por aqui](https://github.com/GuhClemente/Prince-of-Persia-2-SNES-PTBR/issues), que colocamos o seu crédito.
- Projeto de fã, grátis e sem fins comerciais. *Prince of Persia 2*, suas imagens, músicas e marcas pertencem aos seus respectivos donos, que não têm ligação com este trabalho.

Do mesmo autor: [Karamelo Emulador](https://karamelo-emu.com), grátis.
