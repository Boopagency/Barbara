Barbara Fonseca é médica veterinária em Curitiba: consultório no Mossunguê e atendimento em casa. A marca é ela, pelo nome, e não uma clínica. Tudo aqui serve para montar carrosséis e posts estáticos do @barbarafonsecavet com a mesma cara, sempre.

## Quem fala e com quem

- Fala a Barbara, em primeira pessoa, com o tutor. Ela vende pela confiança, explicando o porquê de cada cuidado, e não por abordagem comercial.
- O leitor que ela quer é o tutor gentil e interessado no bem-estar do animal, que entende que "estamos juntos, buscando o melhor para o paciente". Tutor de gato é o mais receptivo a novidade e bem-estar.
- O que ela defende: cada animal é avaliado do seu jeito. "Nem todo cão precisa utilizar antipulgas continuamente", nem todo paciente precisa da vacina de giárdia. Ela não indica nada desnecessário.
- O que ela não quer atrair: quem pede desconto o tempo todo, desconfia de orientação baseada em evidência ou negligencia a saúde do animal. O post afasta esse público mostrando o cuidado, nunca brigando com ninguém.

## Voz

- **Acolhedora em primeiro lugar, técnica em segundo.** Abraça e entende o tutor; depois mostra o porquê, com o detalhe que um tutor consegue usar.
- **Fala direto com o tutor**, frase curta, palavra de consultório. Sem rodeio e sem pose: o post diz o que fazer e por quê.
- **Não é** desafiadora, formal, mandona nem engraçadinha. O humor das artes vem da imagem (o gato no pote, o laço no filhote), não de piada no texto.
- O máximo de provocação é uma pergunta: "Teu gato bebe água suficiente?". Nunca acusar, nunca envergonhar o tutor. Na série "Não fazem…", o alvo é o hábito, não a pessoa.
- **Você ou tu, um por post.** "Tu" sempre conjugado ("tu sabes", "teu gato"); nunca "tu vai". Na dúvida, "você".
- Palavras dela: "pacientinho", "paciente", "tutor". Emojis que ela usa: 💗 🫶 🥰 ☺️, na legenda e com moderação. Na arte, no máximo um emoji, o bicho do assunto.
- Jargão traduzido na mesma frase: "filária, o verme do coração".
- Linha ética: nada de dose, marca de remédio como indicação geral, promessa de cura ou diagnóstico à distância. Quando o assunto pede avaliação, o post termina mandando avaliar.
- Toda informação de saúde passa pela Barbara antes de publicar.

## Escrita sem cara de IA

O texto tem que soar como a Barbara falando no consultório. Corte sem dó:

- Aberturas prontas: "Você sabia que…?", "Vamos falar sobre…", "Neste post…", "Hoje eu vou te contar…", "Muita gente não sabe, mas…".
- Muletas: "É importante ressaltar", "Vale lembrar", "Afinal", "Ou seja", "E o melhor?", "Spoiler:", "Mas calma!", "Fica a dica", "Bora?".
- Construções de efeito: "Não é só X, é Y", "Mais do que X, é Y", pergunta seguida de resposta de uma palavra ("O resultado? Saúde."), frase de três adjetivos ("cuidado, carinho e atenção").
- Palavras infladas: jornada, universo, mergulhar, desvendar, transformar, essencial, fundamental, incrível, poderoso, segredo, dicas valiosas.
- Apelidos genéricos: "melhor amigo de quatro patas", "peludinho", "pet parent", "filho de quatro patas".
- Travessão para aparte, ponto de exclamação em toda frase, emoji em toda linha, bloco de hashtags na arte, "Conta pra gente!" (ela é uma pessoa: "me conta").
- Dados e porcentagens que não vieram de uma fonte que a Barbara confirmou.
- Teste final: leia em voz alta. Se a Barbara não falaria assim para um tutor na consulta, reescreva.

## Formato

- Carrossel e post estático em **1080 × 1350 px (4:5)**. Carrossel de 7 a 10 slides.
- Margem lateral `margem` (80 px). Texto corrido fica dentro de x 80 a 1000. Manchete e personagem podem ocupar o slide inteiro.
- Uma ideia por slide. Corpo mínimo `texto-menor` (40 px).

## Composição: estilo Figma, com variação a cada carrossel

- **Todo carrossel novo segue o estilo Figma** (`components/EstiloFigma/README.md`). Ele tem oito tipos de slide: capa com foto e palavra gigante, creme com patas, foto com tarja, vinho com título grande, xadrez com cartaz, azulejo com card e bilhete, foto escura com quadro e encerramento só com texto.
- **Dentro do carrossel, os tipos se misturam.** O que dá unidade é a moldura fixa, as cores e as duas fontes. O mesmo tipo não aparece em dois slides seguidos.
- **Entre os carrosséis, a ficha de variação manda.** Antes de montar, preencha a ficha do EstiloFigma. Ela cobre:
  - capa;
  - sequência;
  - número de imagens;
  - fundos;
  - tamanho dos textos;
  - opacidade;
  - posição;
  - encerramento.
- Mude pelo menos 4 desses itens em relação ao carrossel anterior e registre a ficha no histórico. Assim nenhum post sai com a mesma cara do outro.
- **Contraste de tamanho:** cada carrossel tem um slide "grito" (título grande) e um "sussurro" (texto pequeno). O salto de tamanho cria a hierarquia, não a cor.
- **Sublinhado** na expressão-chave do título, uma por slide.
- **Personagem recortado** (PNG sem fundo) e polaroid podem sangrar pela borda, sem cobrir a palavra-chave nem a moldura.
- O que nunca muda: cores, fontes, moldura (símbolo, assinatura, arroba) e o formato 1080 × 1350.

### Outras estéticas (só quando pedirem)

As estéticas editorial e de adesivo abaixo continuam no sistema, para post avulso ou pedido específico. Quando entrarem, valem as regras delas.

### Estética editorial

- **Tipo gigante** (`bf-gigante`, 210 a 360 px, caixa-alta, Parkinsans 800) com o bicho recortado na frente, como capa de revista. Uma palavra só.
- **Letras de revista** (`bf-micro`, 20 px, caixa-alta espaçada): rótulos curtos nos cantos ("Nº 03 · Pele", "Curitiba, dezembro de 2026").
- **Filete** (`bf-regua`) separando rótulo e texto.
- **Faixa no pé** (`bf-faixa-pe`, sálvia, creme ou ameixa) com a frase que puxa o próximo slide.
- **Foto emoldurada** (`bf-quadro`) com borda creme de 8 px, sempre no mesmo lugar dentro do carrossel.
- **Paginação** (`bf-pagina`, "02/08") no canto, igual em todos os slides do carrossel.

### Estética de adesivo

- **Mancha orgânica** (`bf-mancha`) atrás do bicho recortado, em sálvia, rosa (`ameixa-200`), creme ou ameixa. Um pouco maior que o recorte.
- **Recorte com contorno** creme (`bf-contorno`), como um adesivo colado no slide.
- **Uma palavra à mão** (`bf-mao`, fonte Caveat) dentro da manchete, ou um comentário curto solto (`bf-mao-solta`): "fofo", "mesmo parecendo ótimo!". No máximo uma por slide.
- **Onda** (`bf-onda`) atravessando o slide atrás de tudo, uma por slide.
- **Mini adesivos** (`bf-adesivo`: pata, coração, brilho, alerta, flor), de 2 a 4 por slide, girados, perto do recorte. Eles substituem o emoji: emoji continua fora da arte.
- **Marca-texto** (`bf-marca`) numa palavra do texto.
- Dose: capa e um ou dois slides por carrossel. O resto segue limpo.

## Cores

- Três cores fazem a marca: `ameixa` (principal), `creme` (respiro) e `salvia` (apoio). `vinho` e `papel` são as variações de fundo.

| Fundo | Classe | Texto | Uso |
| --- | --- | --- | --- |
| `ameixa` #653A47 | `bf-slide--ameixa` | `creme` | Padrão. Encerramento, números, texto. |
| `vinho` #3D101E | `bf-slide--vinho` | `creme` | Manchete lateral com recorte, foto emoldurada. |
| `creme` #F7F0E4 | `bf-slide--creme` | `ameixa` | Manchete com recorte e patas fortes, meio a meio. |
| `papel` #F4EFE6 | `bf-slide--papel` | `ameixa` | Cartão e texto puro. |
| `salvia` #A0AD90 | `bf-slide--salvia` | `creme` em 50 px ou mais; `ameixa-ink` abaixo | Alternância, encerramento, estático. |
| foto | `bf-slide--foto` | `creme`, sempre com tarja ou `bf-scrim` | Capa e conteúdo. |

- Nunca branco puro, preto puro, degradê colorido ou cor fora da lista. Não existe azul clínico nesta marca.
- No estilo Figma os fundos alternam dentro do carrossel (foto, creme, vinho, xadrez, azulejo, sálvia), seguindo a ficha de variação.
- Creme sobre `salvia` tem contraste baixo (2,1:1): só em texto de 50 px ou mais.

## Tipografia

- **Parkinsans** nos títulos, manchetes, tarjas, punches e números (400, 700, 800). **Manrope** no texto corrido e na moldura (400, destaque em 700). **Caveat** (700) só na palavra escrita à mão da estética de adesivo, uma por slide. As três no Google Fonts; não troque. **Exceção: os carrosséis no estilo Figma usam Poppins**, a mesma letra das referências (títulos 600, texto 300/400, negrito 600), pra ficarem leves e delicados como elas.
- `bf-gasto` aplica a textura de borda gasta das artes do Figma; use na manchete e na tarja, nunca no texto pequeno.
- Recoleta e Montserrat são do logotipo e do impresso. Não entram no post.

## Moldura fixa

- Todo slide leva o símbolo no canto superior esquerdo (`.bf-logo`), "by barbara f tatsch" no superior direito (`.bf-by`) e "//@barbarafonsecavet" no inferior esquerdo (`.bf-handle`). Mesma posição em todos.
- No post entra só o símbolo, nunca o logotipo completo.

## Tarja

- O título quebrado em linhas, cada linha numa caixa de canto vivo. Use na capa e nos slides sobre foto. `ameixa` é o padrão; `salvia` alterna. 2 a 4 linhas.

## Fotografia

- Primeiro as fotos reais da Barbara (`assets/Fotos`, `assets/Recortes`): pacientes no consultório, ela atendendo, mutirão. Foto real ganha de banco de imagem.
- Banco ou imagem gerada só para personagem lúdico (o gato no pote, o filhote de laço) e nunca de animal doente, ferido ou em sofrimento.
- Rosto do animal livre de texto. Foto com pessoas de fora (mutirão) só com autorização de quem aparece.

## Estrutura do carrossel

1. **Capa:** o gancho em tarja ou manchete. Uma pergunta que o tutor se faz, uma lista com número ou o hábito que ele tem.
2. **Contexto:** a história ou o primeiro item.
3. **Desenvolvimento:** um passo por slide, todos na mesma diagramação.
4. **Virada:** o olhar da veterinária, o que só quem atende sabe.
5. **O que fazer:** a atitude prática.
6. **Encerramento:** amarra o tema e faz um pedido só (comentar, salvar ou enviar).

Post estático: uma manchete, uma explicação curta, um personagem. Funciona sozinho no feed.

## Antes de entregar

- [ ] 1080 × 1350; moldura no mesmo lugar em todos.
- [ ] Só as cores e as duas fontes do sistema.
- [ ] Carrossel no estilo Figma, com a ficha de variação preenchida, pelo menos 4 itens diferentes do anterior e registrada no histórico.
- [ ] Texto lido em voz alta soa como a Barbara; nada da lista "sem cara de IA".
- [ ] Você ou tu, um só, conjugado certo.
- [ ] Informação de saúde conferida pela Barbara; nada de dose ou promessa.
- [ ] Último slide com um pedido só.

## Arquivos

- `components/bundle.css` é a folha de estilo dos slides: as classes `bf-*` dos modelos e, no fim, a seção "ESTILO FIGMA" com as classes do padrão dos carrosséis. Carregue-a e monte cada slide com `components/EstiloFigma/README.md` (carrossel) ou os modelos de `components/<Modelo>/README.md` (avulsos).
- `assets/Logos`: o símbolo em SVG nas três cores e o logotipo completo em PNG. Dentro dos slides o símbolo já vem embutido em `.bf-logo`.
- `assets/Fotos`: fotos reais de pacientes e da Barbara, para exemplo. Em carrossel novo, use a foto que a pessoa enviar.
