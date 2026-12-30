# Como traduzir um jogo de Super Nintendo: nível avançado

**Estudo de caso: Prince of Persia 2 em português do Brasil**

Tradução por @GuhClemente

Este tutorial é o segundo passo. Se você nunca traduziu um jogo de Super Nintendo, comece pelo [tutorial do primeiro Prince of Persia](https://github.com/GuhClemente/Prince-of-Persia-SNES-PTBR/blob/main/tutorial/Tutorial.md). Ele explica endereços, bancos e a troca de um texto por outro.

Aqui os problemas são outros: um jogo sem espaço para acentos, imagens comprimidas e palavras feitas de desenho.

![Antes e depois](imagens/01_antes_e_depois.png)

## 1. O que você vai fazer

| Parte | Como é guardada |
|---|---|
| Cinco cenas da história | um pequeno roteiro com comandos, no banco 31 |
| Letras com acento | não existem; são criadas |
| Menu e opções | listas de desenhos, uma letra por vez |
| Quadro PASSWORD | imagem comprimida, com 256 cores |
| Telas de abertura | quatro imagens comprimidas, com 16 cores |
| Avisos da fase | poucas letras soltas na linha de baixo |
| Créditos | linhas de 32 letras, com outra fonte |

O caminho, com o programa de cada etapa:

1. **Conferir** o jogo: `prepara.py`
2. **Achar** os textos: `textos.py`, `dis.py`
3. **Tirar** as imagens do seu jogo: `extrai.py`, `vram.py`
4. **Traduzir, desenhar e fechar**: `monta.py`
5. **Testar**: `roda.py`, `fases.py`

> Este tutorial cobre textos, letras e telas. A dublagem não faz parte dele.

### O que você precisa ter

- Python 3.10 ou mais novo.
- A **sua** cópia do jogo, versão americana (USA), em `original/usa.sfc`. Ela não vem no pacote.
- O motor de Super Nintendo que vem no [Karamelo](https://karamelo-emu.com). Aqui ele é obrigatório, porque o `extrai.py` precisa rodar o jogo.

```
pip install -r requirements.txt
python ferramentas/prepara.py
```

## 2. Duas regras antes de começar

1. **Nunca altere o original.** Os scripts só leem o `usa.sfc`.
2. **Não publique o jogo nem pedaços dele.** Os arquivos que o `extrai.py` cria vêm do cartucho. Eles ficam no seu computador.

## 3. O roteiro das cenas

O `textos.py` mostra as falas a partir de `31:a8fa`. Os bytes em volta contam o resto:

```
fa fd 03 13 f8 f7 0c f9 4f 4e 45 20 4d 4f 52 4e 49 4e 47 2e 2e 2e fc 04
```

Não é só texto. É um roteiro, e cada byte alto é uma ordem:

| Byte | O que faz |
|---|---|
| `fa` | limpa a caixa de texto |
| `fd 03 13` | põe o texto na coluna 03, linha 13 |
| `f8` | apaga a imagem |
| `f7 0c f9` | mostra a imagem 0c |
| `4f 4e 45...` | as letras: "ONE MORNING..." |
| `fc 04` | espera 4 vezes 32 quadros |
| `ff` | fim da cena |

Descobrir isso é um jogo de comparação. Olhe a cena na tela, olhe os bytes e procure o que se repete.

Com a lista de ordens, dá para reescrever a cena inteira: o texto, o ritmo e a hora de cada imagem. No `monta.py`, uma página fica assim:

```
pag(['NUMA BELA MANHÃ, O PRÍNCIPE', 'CHEGA ÀS PORTAS DA', 'SALA DO TRONO...'], 0x0c)
```

O tempo na tela é calculado pelo tamanho do texto, para dar tempo de ler.

## 4. Mais espaço: aumentar o cartucho

O jogo tem 2 MB e pouco espaço livre. A solução foi aumentar o arquivo para 4 MB:

1. Acrescente 2 MB vazios no fim do arquivo.
2. Mude o tamanho no cabeçalho, em `00:ffd7`, de `0b` para `0c`.
3. Use os bancos novos, a partir do `c0`.

O código e os textos novos ficam todos no banco `c0`. O resto do jogo quase não muda.

## 5. Acentos onde não há lugar

![Como nasce um acento](imagens/02_acento.png)

A letra deste jogo ocupa a altura inteira do quadradinho de 8 por 8. Não sobra nenhuma linha para o acento.

A saída foi desenhar a marca no quadradinho **de cima**. O "Ã" vira duas peças: a letra A na linha do texto e o til na linha acima. Para o "Ç", a marca vai na linha de baixo.

Isso exige um pequeno programa dentro do jogo. A rotina `trata`, no `monta.py`, entra no lugar em que o jogo lê cada letra:

1. O código é menor que `80`? É uma letra comum e segue normal.
2. Está entre `80` e `8b`? É uma letra acentuada.
3. A rotina desenha a marca acima ou abaixo.
4. Depois devolve a letra sem acento, e o jogo desenha como sempre.

Três detalhes deram trabalho:

- **A borda da caixa.** Na primeira linha, o acento cai em cima da moldura. Foram desenhadas marcas com a borda junto.
- **A limpeza.** O jogo limpava só as linhas de texto. Os acentos antigos ficavam na tela. A ordem `fa` passou a limpar também as linhas do meio.
- **O envio.** O jogo mandava 5 linhas para o vídeo. Agora manda 7. Sem isso, os acentos da ponta não apareciam.

## 6. Imagens comprimidas

O quadro "PASSWORD" não existe aberto no cartucho. Ele está comprimido.

Dá para estudar a compressão e escrever um programa que a desfaz. Mas há um atalho: **o jogo já sabe fazer isso**. Deixe-o rodar até a imagem aparecer e leia a memória de vídeo.

```
$env:NUCLEO = "C:\Karamelo\cores\snes.dll"
python ferramentas/extrai.py
```

O script pede ao jogo, numa cópia, que mostre o quadro no lugar da primeira imagem da história. Depois copia o desenho pronto.

Para olhar a memória de vídeo por conta própria, salve o estado com `r` no `roda.py` e use o `vram.py`.

## 7. De PASSWORD para SENHA

![O quadro da senha](imagens/03_senha.png)

"PASSWORD" já tem o S e o A. Faltavam E, N e H.

As três foram desenhadas com o mesmo degradê de metal: o script lê a cor de cada linha no S original e pinta as letras novas com ela. Por isso parecem da mesma família.

Na volta, não é preciso comprimir de novo. Uma rotina fica na entrada do descompactador:

- A imagem pedida é a 0? Entrega o quadro novo, sem compressão.
- É outra? Segue para a rotina original.

> **Erro real:** entre as fases, o quadro aparecia embaralhado. O jogo buscava a mesma imagem por outro caminho, com um endereço diferente do que eu tinha anotado. A lição: teste a imagem em **todas** as telas em que ela aparece.

### As telas de abertura

Antes do menu passam quatro telas: "Licensed by", "Presents", "A game by" e "Code copyright". Cada uma é formada por desenhos de 8 por 8 e por um mapa, que diz qual desenho vai em cada lugar.

Aqui o caminho foi outro. O jogo carrega a tela original normalmente e, logo depois, uma rotina nova manda os desenhos em português para uma área livre da memória de vídeo e troca só o pedaço do mapa que tem texto. O logotipo de cada empresa não é tocado.

O `abertura.py` reaproveita as letras do próprio jogo e desenha as que faltam, como o "a" de "licenciado" e o "A" de "APRESENTA".

## 8. Menus feitos de letras soltas

No menu, cada letra é uma peça com posição própria, de quatro bytes: altura, desenho, atributo e distância. A palavra termina em `7f`.

A função `lista` monta isso a partir de uma palavra comum. Quando há acento, ela põe mais uma peça, oito pontos acima.

As letras que faltavam foram copiadas da fonte da história para posições livres. Antes de usar uma posição, confira se ela está vazia **naquela tela**. Uma posição livre no menu pode estar ocupada na fase.

## 9. Avisos com poucas letras

Durante a fase, a linha de baixo só tem as letras de que o inglês precisava: `P R E S T A M I N U L F` e os números.

Dá para desenhar outras. Mas às vezes basta escolher bem as palavras:

| Inglês | Português | Só usa letras que já existem? |
|---|---|---|
| PRESS START | APERTE START | sim |
| 75 MINUTES LEFT | FALTAM 75 MIN | sim |
| PAUSE | PAUSA | sim |

Um cuidado de português: com 1 minuto, o aviso muda de "FALTAM" para "FALTA". O código confere o número antes de escrever.

## 10. Traduzir sem parecer tradução

| Inglês | Primeira ideia | Como ficou |
|---|---|---|
| A coldness like a shadow passes over him | Uma frieza como uma sombra passa sobre ele | ...e sente um arrepio, como se uma sombra passasse por ele |
| Don't hurt him! | Não o machuquem! | Não machuquem ele! |
| Seize him! | Agarrem-no! | Prendam esse homem! |

Ninguém grita "agarrem-no" num momento de desespero. Pense em quem fala e em como falaria.

## 11. Fechar o jogo

```
mkdir pronto
python ferramentas/monta.py "pronto/Prince of Persia 2 PT-BR.sfc"
```

O script confere cada trecho antes de trocar, encaixa tudo no banco novo e refaz a conta de conferência do cartucho.

## 12. Testar tudo

```
python ferramentas/roda.py "pronto/Prince of Persia 2 PT-BR.sfc" saida "w2500 f w300 f"
python ferramentas/fases.py "pronto/Prince of Persia 2 PT-BR.sfc" saida 0 1 2 3
```

O segundo comando abre as fases pedidas, de 0 a 12, no original e na versão nova. Ele compara as imagens e guarda as duas lado a lado.

### Lista de testes

- As quatro telas de abertura, esperando e pulando com Start
- As cinco cenas até o fim
- Pular uma cena com Start, na hora em que o texto está sendo escrito
- Menu, opções e som
- Senha, no menu e entre as fases
- Pausa e avisos de tempo, com 1 minuto e com mais
- As 13 fases abrindo
- Final e créditos até "FIM"

## 13. O que este trabalho não cobre

- O logotipo do título ficou como no original.
- Há uma introdução guardada no cartucho que o jogo nunca mostra. Ela continua em inglês.
- As fases foram abertas e comparadas, mas não jogadas até o fim.
- As vozes: a dublagem está pronta no patch, mas não é explicada aqui.

## Os scripts

| Arquivo | Para que serve |
|---|---|
| `ferramentas/prepara.py` | confere a versão do jogo |
| `ferramentas/textos.py` | lista os textos e os endereços |
| `ferramentas/dis.py` | mostra o código do jogo e quem usa um endereço |
| `ferramentas/extrai.py` | tira as letras e o quadro da sua cópia |
| `ferramentas/abertura.py` | desenha as telas de abertura em português |
| `ferramentas/vram.py` | desenha a memória de vídeo numa imagem |
| `ferramentas/monta.py` | cria o jogo em português, só com textos |
| `ferramentas/roda.py` | roda o jogo sozinho e tira fotos |
| `ferramentas/fases.py` | compara as fases com o original |

Prince of Persia 2 pertence aos seus respectivos donos. Este material não inclui o jogo e não tem ligação com os donos da marca.
