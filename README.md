# Barrio Café e Bar — Stories e posts

Peças para o Instagram do Barrio (Olinda-PE).

## Identidade visual
- **Cores:** mostarda viva `#e2a210` (fundo), marrom `#4a2a1a` (títulos e faixa), marrom médio `#7a4528`, creme `#f6ecd6`, vermelho `#c4271c` (só nas estrelinhas `.estrela`).
- **Fontes:** Fraunces (títulos) e Josefin Sans (textos), em `marca/fontes`.
- **Base comum:** `marca/barrio.css`. Logo sem fundo em `marca/logo`.
- **Formatos:** story 1080×1920, post 1080×1350 (4:5).
- **Animação:** suave, no máximo 1,5 s. Todo texto já aparece no primeiro quadro (nada começa invisível). Depois seguem microanimações suaves até o fim (estrelas, foto, fundo, selo, brilho da faixa); o texto fica parado.
- **Texto:** frases curtas, letra grande, linguagem direta.

## Vídeo da casa dentro da peça
Um elemento com `data-video="../../videos/arquivo.mp4"` recebe o vídeo (com áudio), com cantos arredondados. Corte o trecho antes em `videos/` com 15 s.
Peça com `data-estatico` na `.peca` (ex.: WhatsApp) gera só a imagem.

## Como gerar
```
npm install
npm run render -- pecas/2026-10-19-dobradinha
```
Gera em `exportado/` um PNG (imagem final) e um MP4 de 15 s (duração de um story) (animação + imagem parada) para cada `.html` da pasta.

Para uma nova peça, copie uma pasta de `pecas/`, troque foto e textos e rode o comando.

## Pesquisa estética e símbolos pernambucanos
Veja `pesquisa/estetica.md` (público, estudos, referências, as três linguagens Cordel / Ladeira / Lambe-lambe) e o mostruário em `pesquisa/mostruario/mostruario.png`. Símbolos prontos em `marca/simbolos/` com estilos em `marca/simbolos.css`.

## Variar sempre
O que fica fixo: cores, fontes, padrão de azulejo, logo e estrelinhas.
O que muda de uma peça para outra: o layout e a frase de fechamento. Não repetir o mesmo layout nem o "Vem almoçar no Barrio" em dias seguidos.

| Peça | Layout | Fechamento |
|---|---|---|
| 2026-10-19 dobradinha | foto em moldura no centro, faixa marrom embaixo | "Vem almoçar no Barrio" |
| 2026-10-20 enquete | duas fotos cheias, faixa diagonal com espaço para a enquete | (sem faixa; enquete) |
| 2026-10-22 pandeirada | story: vídeo em tela cheia com etiqueta "Hoje 19h" e cartão embaixo; WhatsApp: foto em pé + cartões | couvert + endereço |
| 2026-10-23 sexta retrô | DJ recortado na frente de um disco de vinil girando, raios retrô, faixa de 3 cartões (data/hora/couvert) | sem frase; só as informações |
| 2026-10-24 fino do samba | fundo marrom (noite), arco mostarda tipo palco com o cantor recortado, letras creme | "Samba, boa música e gente boa" |
| 2026-10-27 festa do Lula | Lambe-lambe de militância: faixa vermelha LULA, foto colada com fita, selo 81 anos, fachada do Barrio sutil no fundo amarelo | Som na Rural com a Orquestra de Babá e convidados |
| 2026-10-27 tá lindo | Ladeira: bandeirinhas, título grande à esquerda, duas fotos reais da festa coladas como retrato | "Tá lindo!" |
| 2026-10-27 som na rural | Cordel sobre vídeo: vídeo real da noite em tela cheia com som, dois cartões de papel com moldura de cordel (em cima e embaixo) | logos Som na Rural + Barrio |
| 2026-10-29 dobradinha | Lambe-lambe de comida: TEM em vermelho, faixa marrom DOBRADINHA, foto colada com fita, barra de azulejo | "Vem almoçar com a gente" |
| 2026-10-31 radiola de ficha | cartaz de show: cantor grande sem moldura à direita, faixa marrom inclinada com letreiro correndo, ficha girando, faixa de informações de ponta a ponta, logo no topo | "Vai ser muito massa" (frase da dona) |
| 2026-10-31 radiola ao vivo | vídeo real na íntegra com som, topo amarelo com título e logo, letreiro "Ao vivo no Barrio" correndo, faixa de baixo marrom/amarela | "Você escolhe a música, ele toca" |
| 2026-11-02 fechado finados | aviso sóbrio: amarelo com fachada suave, logo grande no centro, faixa marrom FECHADOS de ponta a ponta | "Até breve." |
| 2026-11-07 exposição 10 anos | folheto de cordel em papel creme, torto sobre o amarelo, com xilogravura de Olinda (casario, Sé, sol, coqueiro); faixa marrom abertura/visitação | "Você é nosso convidado." |
| 2026-11-07 story obrigado | fotos da abertura passando uma a uma num retrato grande (como álbum), OBRIGADO! no topo, faixa "a exposição continua" | "Venha ver de perto." |
| 2026-11-10 mosaico pratos | mosaico de 3 fotos em quadros creme com nome em faixa marrom, sobre amarelo (story + WhatsApp quadrado) | "Vem almoçar com a gente." |
| 2026-11-12 prontinho te esperando | foto real do salão em tela cheia, texto creme sobre o teto (degradê marrom suave), foto se dissolvendo num pé amarelo com azulejo, frase marrom grande | "Vem pra cá!" |
| 2026-11-12 tá todo mundo aqui | igual ao "prontinho" (versão mostarda): foto do salão cheio em tela cheia, texto creme sobre o teto, pé mostarda pequeno | "Vem pra cá!" (pedido da dona) |
| 2026-11-21 Elaine Flor e Banda | story: vídeo real da banda em tela cheia com som, topo mostarda com logo + nome, pé mostarda com dia/hora; WhatsApp quadrado e feed: mesma ideia com foto | "Aqui no Barrio" |
| 2026-11-22 Elaine Flor no Barrio (registro) | vídeo real da fachada à noite em tela cheia (42 s, trecho com gente passando cortado), sem barras: só logo pequena no canto e nome com véu escuro leve no pé | "No Barrio · 21/11" |
| 2026-11-27 Selo Não é Não | vídeo-convite de Vivi Farias e Dani Portela no meio (laterais desfocadas), topo mostarda com logo + título, pé mostarda com nomes, cantora, dia/hora | "Aqui no Barrio" |
| 2026-11-28 selo: primeiro de PE | carrossel 4:5 (1080x1350) com as 3 fotos 3:4 INTEIRAS e laterais mostarda fininhas (placa do selo, show, fachada), texto creme sobre véu escuro leve no pé, logo mostarda no canto | "foi aqui no Barrio!" / "Obrigado, gente!" |
| 2026-11-28 selo: story vídeo | vídeo real da noite (placa do selo → show) em tela cheia, sem barras: logo pequena no canto e texto com véu escuro leve no pé | "foi aqui no Barrio!" |
| 2026-11-28 Claudinha com o selo | foto da dona segurando o selo, recortada logo abaixo do selo, ocupando quase toda a tela; pé mostarda com azulejo e frase marrom | "Aqui, não é não!" |
| 2026-11-28 Radiola de Ficha (Baracho) | feed feito em outra conversa (guardado); story igual ao feed (letreiro inclinado acima da cabeça, adesivo marrom, faixa de 3 informações); story com vídeo; WhatsApp quadrado com foto à esquerda | "Vai ser muito massa" |
| 2026-12-04 Pandeirada | foto do cartaz limpa (sem estrela, renda e letreiro); pandeiro grande em tela cheia; topo e pé mostarda com azulejo; ondas de som creme saindo do pandeiro; título "batendo" no ritmo | "Aqui no Barrio" |
| 2026-12-05 Pandeirada no Barrio | vídeo do show com os três músicos grandes; topo mostarda com logo e título; pé com os nomes como créditos, cada um embaixo de quem toca (nome, sobrenome, instrumento) | "Que sexta boa aqui no Barrio!" |
| 2026-12-05 Pandeirada no Barrio (2) | vídeo em tela cheia sem faixa em cima; logo redonda no canto; etiquetas mostarda com o nome no pé de cada músico (boiando); letreiro mostarda arredondado embaixo com o título | "Sexta de batuque aqui no Barrio!" |
| 2026-12-07 Caldeirada | foto nova em tela cheia (logo antiga apagada); letreiro mostarda arredondado no topo com logo + "Tá deliciosa a Caldeirada"; ingredientes em plaquinhas marrons pulsando; vapor subindo do prato; pé mostarda pequeno | "no tempero verde e leite de coco fresquinho" |
| 2026-12-12 Dobradinha | reels-história: vídeo cheio (adesivos antigos cobertos), logo redonda solta + letreiro arredondado embaixo; reels-convite: letreiro no topo e embaixo; story: foto da tigela no meio sobre a própria foto desfocada, vapor, letreiros arredondados | "Vem se sentir em casa!" |
| 2026-12-17 Ova de peixe frita | story: foto passeando devagar pelo prato (do limão à cebola), faixas mostarda finas, carimbo redondo girando "Pratos inusitados · Iguarias do Barrio" com "Vem provar" no meio; quadrado igual parado | "Vem te surpreender!" |
| 2026-12-18 Rabada | story com o vídeo (frase e @ antigos escondidos, vídeo mais lento), topo mostarda com logo + "Rabada" balançando, vapor; WhatsApp com folga em cima e embaixo | "Se desmancha na boca" |

Microanimações (desde 2026-10-20): estrelas pulsando e girando, foto se aproximando devagar, fundo deslizando, selo balançando, brilho na faixa a cada 4,5 s.
