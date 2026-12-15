Estilo Figma é o padrão de todos os carrosséis novos da Barbara: oito tipos de slide que se misturam dentro do mesmo carrossel, com a moldura sempre igual e uma ficha de variação que faz cada carrossel sair diferente do anterior.

- **Você fornece:** o roteiro aprovado (slide a slide), as fotos e recortes que a pessoa mandar, e o histórico abaixo.
- Cada slide é um `<section class="s FUNDO">` de 1080 × 1350 com a moldura: `<i class="bf-logo"></i><p class="by">by barbara f tatsch</p><p class="handle">//@barbarafonsecavet</p>`. As classes estão no fim de `components/bundle.css`, na seção "ESTILO FIGMA".
- Os textos do preview são de carrosséis já aprovados. Texto novo de saúde passa pela Barbara antes de publicar.

## Os 8 tipos de slide

| Tipo | Fundo e classes | Quando usar |
| --- | --- | --- |
| **F1 · Capa foto + gigante** | `s foto-s` · `foto`, `sombra-baixo` ou `sombra-topo`, `capa-bloco` com `etiqueta`, `gigante`, `sub-gigante` | Sempre na capa. Foto clara pede `gigante--escuro` e `sub-gigante--escuro`, sem sombra. |
| **F2 · Creme com patas** | `s creme` · `pata` (3 a 5), `fundo-palavra`, `miolo` com `titulo`, `corpo`, `fecho` | A explicação principal. Aceita `polaroid` ou `recorte` ao lado. |
| **F3 · Foto + tarja** | `s foto-s` · `grupo-topo` ou `grupo-baixo`, `bf-tarja` (ameixa) ou `bf-tarja--salvia`, `texto-foto` ou `texto-mini` | Um item da lista com foto lúdica. |
| **F4 · Vinho + título grande** | `s vinho` · `e5-titulo`, `e5-texto`, `fundo-palavra`, `recorte` opcional | A virada: o olhar da veterinária. |
| **F5 · Xadrez + cartaz** | `s xadrez` ou `s xadrez--salvia` · `miolo` com `cartaz` | Uma regra ou um alerta curto. |
| **F6 · Azulejo + card + bilhete** | `s azulejo` (rosé) ou `s azulejo azulejo--salvia` · `card-foto` com `tarja-card`, `bilhete` | Um item com foto que pede comentário mais longo. |
| **F7 · Foto escura + quadro** | `s` · `fundo-escuro`, `e7-titulo`, `e7-quadro`, `e7-texto` | A Barbara falando em primeira pessoa (foto dela). |
| **F8 · Só texto** | `s creme` (ou `vinho`, `salvia`) · `e8-texto`, `fundo-palavra` | Encerramento com um pedido só. |

**Peças soltas que entram em qualquer tipo:**
- `etiqueta`, a faixa entre colchetes. Rosé por padrão ou `background-color:#A0AD90` (sálvia).
- `polaroid`, com legenda em `span`.
- `recorte`, um PNG sem fundo.
- `fundo-palavra`, a palavra gigante quase transparente.
- `pata`.
- `pag`, a paginação.

## Processo: a ficha de variação

Todo carrossel novo começa preenchendo esta ficha. A regra é simples: **mudar pelo menos 4 dos 8 itens em relação ao carrossel anterior** do histórico, e nunca repetir a ficha inteira de nenhum dos três últimos.

1. **Capa**
   - Onde fica o bloco: no topo ou no pé.
   - Ordem do bloco:
     - etiqueta antes do gigante;
     - etiqueta depois do gigante;
     - sub-gigante antes do gigante.
   - Cor da etiqueta: rosé ou sálvia.
   - Foto: escura (texto creme) ou clara (texto ameixa).
   - Tamanho do gigante: entre 120 e 170 px.
2. **Sequência**
   - De 6 a 9 slides. F1 abre e um pedido fecha.
   - No miolo, pelo menos 4 tipos diferentes.
   - O mesmo tipo nunca aparece em dois slides seguidos.
   - F3 no máximo duas vezes.
3. **Número de imagens**
   - Conte fotos, polaroids, quadros, cards e recortes. Varia de 2 a 7.
   - Se o anterior teve 5 ou mais, este fica com 4 ou menos e se apoia em F4, F5 e F8.
   - E o inverso também vale: se o anterior teve poucas, este pode ter mais.
4. **Fundos de texto**
   - Use pelo menos um fundo que o anterior não usou.
   - Fundos disponíveis:
     - vinho;
     - xadrez ameixa;
     - xadrez sálvia;
     - azulejo rosé;
     - azulejo sálvia;
     - creme com patas;
     - creme liso;
     - sálvia liso.
5. **Tamanho dos textos**
   - Escolha um slide "grito", com o título no topo da faixa, e um slide "sussurro", com o texto no pé da faixa.
   - Faixas de tamanho:

     | Classe | Tamanho (px) |
     | --- | --- |
     | `gigante` | 120 a 170 |
     | `titulo` | 100 a 150 |
     | `e5-titulo` | 100 a 130 |
     | `corpo` | 46 a 58 |
     | `texto-foto` e `texto-mini` | 40 a 50 |
     | `e8-texto` | 64 a 80 |

   - Abaixo de 40 px não entra.
6. **Opacidade e luz**
   - `fundo-palavra`: de .05 a .16.
   - Sombra da foto: de .55 a .88 no ponto mais escuro.
   - Foto escura do F7: `brightness` de .30 a .50.
   - Patas: sim ou não, de 3 a 5, com tamanho de 300 a 500 px e giro livre.
7. **Posição**
   - Tarja no topo ou no pé.
   - Texto alinhado à esquerda ou centralizado.
   - Recorte ou polaroid à direita ou à esquerda, e com qual giro.
8. **Encerramento**
   - F8 em creme, vinho ou sálvia, ou F7 com a Barbara.
   - A pergunta muda de assunto a cada post.

Depois de montar, registre a ficha no histórico, com a linha mais nova no topo.

## Variações livres

Os 8 tipos são ponto de partida, não forma. Um carrossel pode (e deve) fugir deles:

- **Texto fora da esquerda.** Centralizado (`.centro`), justificado (`.justo`, só com coluna larga; em coluna estreita os buracos entre palavras ficam feios), ou uma frase solta no meio do slide (`.frase`).
- **Mais de uma foto.** Capa com 3 fotos em pé (`.moldura-foto`, levemente giradas), capa em 3 faixas de foto empilhadas de cima pra baixo (`.faixas`, nunca colunas em pé), dupla de fotos (`.redondo`), foto em cima e texto embaixo, foto vertical ao lado do texto, foto cheia com polaroids por cima.
- **Número grande** (`.num`) pra passo a passo e pra V3/V4/V5.
- **Gráfico simples** (`.barra`) quando o conteúdo é proporção, como a troca de ração.
- **Foto de fundo com vidro.** Foto cheia e o texto num painel borrado por cima (`.vidro` claro ou `.vidro--escuro`). Posicione o painel onde não cobre o rosto do bicho.
- **Textura, pra não ficar seco.** Cetim cinza por cima dos fundos lisos (`.textura--cetim` no creme e no sálvia, `.textura--escura` no vinho e no ameixa). Xadrez pintado à mão como fundo de cartaz: `textura-xadrez-verde` ou `textura-xadrez-ameixa` (a versão azul original não entra, foge da paleta). Palavra de fundo pode ir borrada (`.fundo-palavra.borrado`).
- Espaço de foto ainda sem imagem: `.vaga` (rosé), `.vaga--escura` ou `.vaga--salvia`, com a descrição entre colchetes.

Na ficha, anote quais variações livres entraram, pra o próximo usar outras.

## Como fechar o carrossel

O último slide entrega algo que a pessoa salva e volta pra consultar. Pedir pra comentar ou seguir não é o padrão: no máximo um carrossel por leva fecha com convite (de preferência o que puxa atendimento, "me chama no direct").

Formatos que já funcionaram:

- **Resumo em dois cartões**, tipo "Normal" x "Me chama" (pós-vacina).
- **A lista inteira numa tela**, em etiquetas soltas, com a regra em uma linha embaixo (frutas).
- **A lista riscada** por cima da foto da capa, borrada (o que faz mal).
- **Tabela de comparação** com bolinhas cheias e vazias (V3, V4, V5).
- **Frase registrada da Barbara**, com a foto dela pequena (FeLV). Só frase que ela disse de verdade.

## Histórico

| Carrossel | Capa | Sequência | Imagens | Fundos de texto | Encerramento |
| --- | --- | --- | --- | --- | --- |
| V3, V4 ou V5? | meio a meio, foto em cima, gigante escuro centralizado | capa, 3 números gigantes, F3, F8 (6) | 2 | creme, vinho, sálvia | F8 creme centralizado |
| FeLV, a leucemia felina | 3 faixas de foto, tudo centralizado | capa, creme centro, F3 tarja topo, frase solta, F5 centro, F6, F4, F8 (8) | 5 | creme, vinho, xadrez sálvia, azulejo rosé, ameixa, sálvia | F8 sálvia |
| Você sabe ler o rótulo da ração? | pé, gigante 120 antes da etiqueta | capa, 6 passos numerados (esquerda, centro, cartaz, tarja, justificado, cartaz em lista), frase solta, F7 (9) | 3 | creme patas, vinho, xadrez sálvia, xadrez ameixa, ameixa | F7 Barbara |
| Quem diria? Esses também fazem mal | topo centralizado, foto escura | capa, vinho centro, F3, F2, meio a meio, F5, frase solta, F8 (8) | 3 | vinho, creme patas, sálvia, xadrez sálvia, ameixa | F8 creme |
| Frutas que seu cão pode comer | foto cheia + 2 polaroids (3 fotos) | capa, frase solta, dupla de fotos, F4, F6, F5, foto vertical ao lado, F3 tarja topo, F8 (9) | 8 | creme, vinho, ameixa, azulejo sálvia, xadrez ameixa | F8 vinho centralizado |
| Tomou vacina hoje? | trio de fotos em pé no creme, texto centralizado embaixo | capa, creme centro, F3, F5, meio a meio justificado, vinho justificado, F7, F8 (8) | 6 | creme, vinho, xadrez sálvia, ameixa, sálvia | F8 sálvia centralizado |
| Ceia de Natal: um pedacinho pode? | topo, sub antes, gigante 156, sem etiqueta, foto escura | F1 F8 F2 F4 F5 F2 F5 F4 F3 F5 F8 (11, a pedido do roteiro) | 2 | vinho, creme patas, xadrez sálvia, creme liso, azulejo rosé, xadrez ameixa, sálvia liso | F8 sálvia |
| O que seu pet tenta te dizer | topo, gigante 126, etiqueta sálvia depois, foto escura + texto no pé | F1 F2 F4 F6 F3 F5 F7 F8 (8) | 5 | creme patas, vinho, azulejo sálvia, xadrez sálvia | F8 creme |
| Se eu pudesse dar só um conselho | pé, sub antes, gigante 150, etiqueta sálvia depois | F1 F2 F3 F4 F3 F7 F8 (7) | 5 | creme patas, vinho | F8 creme |
| Esses alimentos podem ser prejudiciais | pé, etiqueta sálvia antes, gigante 150 | F1 F2 F4 F3 F5 F6 F3 F8 (8) | 4 | creme patas, vinho, xadrez ameixa, azulejo rosé | F8 creme |
| O que ele tenta te dizer na hora da vacina | topo, foto clara, gigante escuro 128, etiqueta sálvia depois | F1 F3 F2 F4 F5 F3 F8 (7) | 5 | creme patas, vinho, xadrez ameixa | F8 creme |
| Toxoplasmose é doença do gato? | pé, etiqueta rosé antes, gigante 138 | F1 F2 F3 F4 F3 F7 F8 (7) | 5 | creme patas, vinho | F8 creme |

**O que o histórico pede pro próximo:**
- Os posts dos guias (dez) abriram as variações livres: trio na capa, faixas, meio a meio, números, frase solta. O próximo pode testar foto vertical ao lado do texto na capa e o gráfico de barras em outro assunto.
- A ceia fechou em F8 sálvia e teve só 2 imagens.
- Todos usaram creme com patas e vinho. Vale um carrossel sem patas, com creme liso ou sálvia liso.
- Etiqueta rosé só apareceu uma vez.
- A capa com foto clara só apareceu uma vez.

## O que nunca muda

- A moldura: símbolo, "by barbara f tatsch" e arroba, sempre nos mesmos lugares.
- As cores do sistema e a letra das referências: **Poppins** em tudo. Títulos em 600 com espaço normal entre as letras, texto em 300 ou 400, negrito em 600. Nada de 700 ou 800 e nada de letra apertada: é isso que deixa o slide leve.
- O formato: 1080 × 1350.
- No máximo um emoji por slide.
- Um pedido só no último slide.
