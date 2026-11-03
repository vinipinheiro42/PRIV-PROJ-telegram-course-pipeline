# LINGUAGENS — Excel: Síntese Unificada (Módulos 1-3)

> Etapa 1.5 do CONTRATO de unificação. Fonte pedagógica: `GRADE_excel.md`. Fontes de conteúdo:
> `TRANSCRICOES/LINGUAGENS/EXCEL/CURSO_EXCEL_01_Impressionador_Hashtag` (**I**),
> `CURSO_EXCEL_02_Curso_Completo` (**C**), `CURSO_EXCEL_03_Joao_Paulo_Lira` (**J**).
> Onde 2+ cursos cobrem o mesmo subtópico, a explicação abaixo é única (fundida); todos os
> exemplos aplicados de cada curso são preservados e creditados. `msg0036` do Impressionador
> (Alinhamento e Bordas) é gap permanente — não foi possível baixar (ver `BRIEFING_TELEGRAM.md`).

---

## MÓDULO 1 — Fundamentos e Interface 🟢

### 1.1 O que é uma planilha eletrônica / por que aprender Excel `[·C·J]`

Uma planilha eletrônica é uma grade composta por **células**, e cada célula é identificada por um
endereço único (letra da coluna + número da linha — ex. `A1`, `B2`). O Excel é, antes de tudo, um
aplicativo de planilhas: tudo o que ele faz gira em torno de organizar informação nessa grade
*(C, msg0007)*.

O **Curso Completo** enquadra o "porquê" em torno de empregabilidade — Excel é a ferramenta de
informática mais usada no mercado de trabalho — e usa a estrutura do curso (módulos básico →
intermediário → avançado, cada um terminando num projeto real) como motivação: sistema de gestão
de frotas, registro de vendas com segmentação de dados, cálculo de IR por faixas de alíquota,
cálculos financeiros, plano de produção com otimização. O projeto final da trilha completa é um
fluxo de caixa com plano de contas, regime de caixa vs. competência e relatórios gerenciais
*(C, msg0003/msg0004)*.

O **João Paulo** reforça o vocabulário desde a primeira aula: "planilha" é o termo técnico
oficial (o que aparece na documentação da Microsoft); "aba" é o apelido popular do dia a dia —
os dois se referem à mesma coisa, e não há problema em usar qualquer um dos dois *(J, msg0004)*.

### 1.2 Nomenclaturas (célula, intervalo, pasta de trabalho, planilha) `[I··]`

O Impressionador detalha a hierarquia de nomes que sustenta todo o resto do curso: uma **célula**
é a unidade básica (interseção de uma linha e uma coluna); um conjunto de células forma um
**intervalo**; o arquivo inteiro do Excel se chama **pasta de trabalho**; e cada uma das "abas"
dentro dela é uma **planilha**. Essa distinção pasta de trabalho ↔ planilha é usada o curso
inteiro (ex.: "proteger planilha" vs. "proteger pasta de trabalho" trabalham em níveis
diferentes) *(I, msg0014)*.

### 1.3 Interface e Guias da Faixa de Opções `[I·C·J]`

Os três cursos concordam na estrutura: a **Faixa de Opções** (ribbon) é dividida em guias —
Página Inicial, Inserir, Layout da Página, Fórmulas, Dados, Revisão, Exibição — e cada guia
concentra um conjunto de FERRAMENTAS relacionadas.

- **Página Inicial**: formatação em geral (fonte, alinhamento, número, estilos, células, edição).
- **Inserir**: tudo que soma um objeto novo à planilha — tabela dinâmica, gráficos, segmentação
  de dados, formas, comentários.
- **Layout da Página**: configuração de impressão e ajustes visuais de página — usada com
  frequência na hora de montar dashboards, quando se quer ocultar tudo que não é o painel final.
- **Fórmulas**: biblioteca de funções por categoria (financeira, lógica, texto, data/hora,
  pesquisa e referência, matemática) — passar o cursor em cima de qualquer função mostra um
  resumo da sintaxe, com link para a documentação completa da Microsoft.
- **Dados**: FERRAMENTAS de manipulação de dados — Power Query, Texto para Colunas, Remover
  Duplicadas, Validação de Dados, Preenchimento Relâmpago.
- **Revisão**: proteção de planilha/pasta de trabalho, comentários, verificação ortográfica.
- **Exibição**: controla o que é exibido na tela (linha de grade, títulos, barra de fórmulas,
  zoom, modo tela inteira) — não afeta o conteúdo, só a visualização *(I, msg0015; C, msg0007;
  J, msg0004)*.

O Impressionador destaca ainda que algumas guias só aparecem quando um recurso é ativado — por
exemplo, a guia **Desenvolvedor**, que só surge depois que o Power Pivot é instalado.

### 1.4 Planilhas (abas): criar, mover, copiar, renomear, colorir `[I·C·J]`

O gerenciamento de planilhas é idêntico nos três cursos, cada um cobrindo um subconjunto de
ações:

- **Criar**: clicar no `+` ao lado das abas, ou botão direito → Inserir → escolher Planilha.
- **Renomear**: duplo clique no nome da aba, ou botão direito → Renomear. O Excel não permite
  duas abas com o mesmo nome, nem nomes com `/`, `\`, `?`, `*`, `[`, `]`, nem em branco, nem acima
  de 30 caracteres *(J, msg0004)*.
- **Mover**: arrastar a aba com o mouse até a posição desejada, ou botão direito → Mover ou
  Copiar → escolher a posição.
- **Copiar**: no mesmo diálogo "Mover ou Copiar", marcar "Criar uma cópia" — o Excel numera a
  cópia automaticamente. Um atalho alternativo: arrastar a aba segurando `Ctrl` — aparece um `+`
  no cursor indicando que vai duplicar, não mover *(J, msg0004)*. Também é possível copiar o
  conteúdo de uma aba inteira selecionando-a pelo canto superior esquerdo (`Ctrl+C`) e colando
  numa aba nova (`Ctrl+V`) — inclusive para um arquivo diferente *(C, msg0022)*.
- **Colorir a aba**: botão direito → Cor da Guia — útil para destacar visualmente uma planilha
  específica (ex.: a de resumo) *(I, msg0016; C, msg0022)*.
- **Excluir**: botão direito → Excluir. Se a planilha tiver conteúdo, o Excel pede confirmação
  (não dá para desfazer com `Ctrl+Z`); se estiver vazia, exclui direto *(I, msg0016; C, msg0022)*.
- **Múltiplas planilhas selecionadas**: segurando `Ctrl` e clicando em várias abas, dá para
  aplicar uma ação (ex. formatação) a todas de uma vez *(J, msg0004)*.
- **Navegação entre abas**: as setinhas ao lado das abas (ou `Ctrl+PageDown`/`Ctrl+PageUp`, ver
  3.6) — `Ctrl+clique` nas setinhas mostra a lista completa de abas *(J, msg0004)*.

**Exemplo aplicado — referência entre planilhas** *(C, msg0022)*: numa pasta de trabalho com uma
planilha por pedido e uma planilha de resumo, o total de cada pedido é referenciado na planilha
de resumo com a sintaxe `'nome_da_planilha'!célula` (ex.: `'Pedido 9.1.20'!F8`) — se o valor
original mudar, o resumo atualiza sozinho. Essa é a base conceitual do que mais tarde vira
fórmulas 3D (módulo 5).

### 1.5 Trabalhando com múltiplas planilhas `[·C·]`

O Curso Completo dedica uma aula específica a esse fluxo, cobrindo inserir/excluir/renomear/mover
uma planilha nova a partir do zero, e reforçando que **excluir uma planilha vazia não pede
confirmação, mas excluir uma planilha com dados sim** — e essa ação não pode ser desfeita
*(C, msg0022)*.

### 1.6 Opções de exibição da planilha (zoom, quebra de página, tela cheia) `[I··]`

A guia Exibição controla o que aparece na tela sem alterar o conteúdo:

- **Linha de grade**, **títulos** (letras de coluna / números de linha) e **barra de fórmulas**
  podem ser ocultados individualmente — útil para deixar um dashboard mais limpo, evitando
  colorir manualmente o fundo de cada célula.
- **Recolher a faixa de opções**: botão direito em qualquer guia → "Recolher a faixa de opções" —
  esconde as FERRAMENTAS, mas elas reaparecem ao clicar no nome de uma guia.
- **Modo de tela inteira**: a setinha (ou os "três pontinhos", dependendo da versão) no canto
  superior direito remove completamente as guias, deixando só a planilha e as abas — ideal
  para apresentar um dashboard já pronto, sem distração visual *(I, msg0017)*.

### 1.7 Alterando o idioma do Excel (impacto nos nomes de função) `[I··]`

Em Arquivo → Opções → Idioma, é possível adicionar e instalar um novo idioma de exibição do
Office. Ao trocar, os nomes de todas as guias e **também os nomes das funções** mudam — por
exemplo, `SOMA` vira `SUM` em inglês. Isso é relevante para quem usa planilhas ou tutoriais em
outro idioma: a lógica da função é a mesma, só o nome muda *(I, msg0018)*.

### 1.8 Inserção e exclusão de dados `[·C·J]`

- **Digitar e navegar**: `Enter` move para a célula de baixo; `Tab` move para a célula da
  direita — o padrão recomendado ao digitar uma linha de tabela é usar `Tab` entre colunas e
  `Enter` só ao final da linha *(C, msg0008)*.
- **Apagar conteúdo vs. excluir célula**: selecionar e apertar `Delete` remove só o conteúdo,
  mantendo a célula (e uma eventual coluna em branco); selecionar a coluna/linha inteira e
  "Excluir" remove a célula em si, deslocando o conteúdo vizinho para ocupar o espaço
  *(C, msg0009)*.
- **Mover/inserir com recortar e colar**: `Ctrl+X` seguido de botão direito → "Inserir células
  recortadas" insere uma linha empurrando as demais, sem sobrescrever nada *(C, msg0009)*.
- **Apóstrofo para forçar texto**: quando o conteúdo digitado começa com `=` (ou é confundido com
  fórmula) e deveria ser tratado como texto literal, prefixar com `'` faz o Excel interpretar
  literalmente *(C, msg0009)*.
- **Quebra de linha automática vs. manual**: `Alt+Enter` insere uma quebra de linha manual dentro
  da célula, sem finalizar a edição (diferente do `Enter` puro, que sai da célula) — muito usado
  em títulos de tabela para caber num espaço menor *(C, msg0008; ver também 2.4)*.

### 1.9 Ocultar e reexibir células, linhas e colunas `[I·C·]`

Ambos os cursos cobrem o mesmo mecanismo, com exemplos complementares:

- **Ocultar**: botão direito na coluna/linha → Ocultar (funciona igual para colunas, linhas e
  planilhas inteiras). Visualmente, uma coluna oculta "some" — a única pista é a sequência de
  letras pulando (ex. de `B` direto para `D`) *(I, msg0032)*.
- **Reexibir**: selecionar o intervalo que engloba a coluna/linha oculta (a de antes + a de
  depois) e usar Reexibir; para reexibir tudo de uma vez, clicar no triângulo no canto superior
  esquerdo (seleciona a planilha inteira) e Reexibir *(I, msg0032; C, msg0013)*.
- **Boa prática ao herdar planilha de terceiros**: sempre reexibir tudo primeiro, para saber o
  que existe antes de trabalhar — planilhas de outras pessoas podem ter colunas ocultas que
  escondem lógica importante *(I, msg0032)*.
- **Caso de uso real** *(C, msg0013)*: numa planilha de pontuação de clientes, os cálculos
  intermediários (pontos por tempo, por compra, por inadimplência) ficam em colunas visíveis
  durante o desenvolvimento — mais fácil de auditar — e depois são ocultados, deixando visível
  só o resultado final para o usuário. Separar o cálculo em passos simples e só depois esconder
  é citado como boa prática de manutenção.
- Atalho relacionado: segurar `Ctrl` e apertar seta mostra a real extensão do Excel — até a
  coluna `XFD` e a linha `1.048.576` — útil para ocultar tudo que não faz parte da área de
  trabalho *(C, msg0013)*.

### 1.10 Ajustar / agrupar linhas e colunas `[I··]`

- **Ajustar largura/altura**: arrastar a borda entre colunas/linhas manualmente, ou duplo clique
  na borda para "autoajustar" ao maior conteúdo. Selecionar várias colunas e duplo clique ajusta
  todas de uma vez. Definir um valor exato via botão direito → "Largura da Coluna" garante
  colunas com o mesmo tamanho *(I, msg0031)*.
- **Cerquilhas (`#####`)**: aparecem quando uma coluna numérica/data está estreita demais para
  exibir o conteúdo — não é erro, só falta de espaço; aumentar a largura resolve *(I, msg0031)*.
- **Agrupar (estrutura de tópicos)**: guia Dados → Agrupar cria um controle `+`/`−` que oculta ou
  exibe um bloco de colunas/linhas com um clique, em vez de ocultar manualmente. Suporta
  subgrupos aninhados (níveis 1, 2, 3...), e "Desagrupar" remove um nível por vez. É uma
  alternativa mais profissional a ocultar manualmente, porque deixa a planilha pronta para o
  usuário expandir/recolher sozinho *(I, msg0033)*.

### 1.11 Excluir vs. limpar células (a diferença que gera bug) `[I··]`

- `Delete` apaga o **conteúdo**, mas mantém a célula (e a formatação) no lugar.
- Botão direito → "Excluir" remove a **célula inteira**, deslocando as vizinhas.
- "Limpar" (ícone de borracha, Página Inicial) tem três variantes: **Limpar Formatos** (mantém o
  valor, remove só a aparência), **Limpar Conteúdo** (mantém a formatação, remove o valor — se
  digitar um valor novo na mesma célula, ele herda a formatação antiga) e **Limpar Tudo**
  (remove os dois). Isso explica um bug comum: alguém limpa um valor e o próximo dado digitado
  "vem formatado sozinho" — porque só o conteúdo foi limpo, não a formatação *(I, msg0034)*.

---

## MÓDULO 2 — Formatação 🟢

### 2.1 Fonte e preenchimento `[I·C·J]`

O grupo "Fonte" da guia Página Inicial controla a aparência do texto (tamanho, cor, negrito,
itálico, sublinhado — simples ou duplo) e o preenchimento (cor de fundo da célula) — dois
conceitos que os três cursos tratam como independentes: **fonte é a cor do texto**, **preenchimento
é a cor do fundo** *(I, msg0035)*. Além da paleta padrão, "Mais Cores" abre um espectro completo
com código **RGB** — os três valores vermelho/verde/azul que juntos determinam qualquer cor
(útil para replicar exatamente uma cor de marca ou de um site) *(I, msg0035)*. O João Paulo cobre
o mesmo grupo dentro do "Basicão", como parte do apanhado geral da interface *(J, msg0004)*.

### 2.2 Alinhamento e bordas `[I·C·J]`

> ⚠️ Não é possível confirmar a explicação original do Impressionador para este subtópico: o
> vídeo correspondente (`msg0036`) sofreu um corte de download determinístico e permanece como
> gap não resolvido (ver `BRIEFING_TELEGRAM.md`). A cobertura abaixo vem de C e J.

O padrão do Excel é alinhar números à direita e texto à esquerda — isso serve como pista visual
para saber se o Excel reconheceu algo como número ou como texto *(J, msg0004)*. O alinhamento
horizontal/vertical (esquerda/centro/direita, topo/meio/base) é configurável nos botões do grupo
Alinhamento; alinhar verticalmente ao meio é especialmente importante quando uma linha cresce por
causa de quebra de texto automática, para não deixar tudo "grudado" embaixo *(C, msg0010)*.
Bordas são configuradas pela caixinha "Borda" (Página Inicial): predefinidas (todas as bordas,
borda superior espessa) ou personalizadas via "Mais Bordas" — onde dá para escolher estilo
(pontilhado, contínuo, espesso), cor, e exatamente onde aplicar (topo, base, laterais, entre
células) *(C, msg0011)*.

### 2.3 Mesclar e centralizar (e por que evitar em base de dados) `[I··]`

Mesclar e centralizar funde um intervalo de células em uma só, útil para títulos gerais acima de
uma tabela. **O alerta central da aula**: numa base de dados, mesclar células quebra a seleção de
colunas (selecionar a coluna inteira "vaza" para as colunas vizinhas por causa da célula
mesclada) e atrapalha fórmulas mais adiante. Regra prática: **nunca mesclar em bases de dados**;
em um dashboard ou painel visual, com poucos valores, pode ser usado com cautela. "Desfazer
Mesclagem" reverte a operação *(I, msg0037)*.

### 2.4 Quebra de texto automática `[I··]`

Duas formas de quebrar uma linha dentro da célula: **manual** (`Alt+Enter`, escolhendo
exatamente onde quebrar — comum em cabeçalhos de tabela) e **automática** ("Quebrar Texto
Automaticamente", Página Inicial — a quebra se ajusta dinamicamente conforme a largura da
coluna muda) *(I, msg0038)*.

### 2.5 Formatação estrutural vs. formatação de células `[··J]`

Conteúdo exclusivo do João Paulo, coberto dentro do apanhado geral de formatação de números
(ver 2.6): a distinção entre formatar a estrutura (largura, altura, congelamento) e formatar o
conteúdo da célula em si (fonte, cor, tipo de número) *(J, msg0004)*.

### 2.6 Formatação de números (moeda, percentual, data, contábil) `[I·C·]`

Os três formatos convergem no mesmo princípio central, explicado com mais profundidade pelo
Impressionador: **o valor por trás da célula nunca muda — só a forma de exibição muda**. Uma
data é, internamente, um número: o Excel conta os dias a partir de 1º de janeiro de 1900 (que é
o número 1); o número 2 é 2 de janeiro de 1900, e assim por diante — por isso subtrair duas datas
"por baixo dos panos" é uma subtração de números inteiros *(I, msg0040; C, msg0012 chega à mesma
conclusão por outro caminho, mostrando que mudar o formato de uma célula não altera o que está
na barra de fórmulas)*. O João Paulo ilustra o mesmo com moeda/porcentagem: `100%` corresponde ao
valor `1`; digitar `0,1` e formatar como porcentagem dá `10%` — inverter esse raciocínio (digitar
`10` esperando `10%`) é o erro mais comum de iniciante, e resulta em `1000%` *(J, msg0004)*.

Formatos cobertos nos três cursos: Geral, Número, Moeda, Contábil (moeda alinhada à esquerda,
número alinhado à direita — puramente estético), Data (abreviada/completa), Hora, Porcentagem,
Fração, Científico, Texto. `Ctrl+1` abre a janela completa de formatação de células, com mais
opções do que a caixinha rápida da guia Página Inicial *(I, msg0041)*.

### 2.7 Formatos para exibição de dados `[·C·]`

Aula dedicada do Curso Completo aprofundando cada formato padrão do Excel lado a lado, incluindo
a mecânica de criar um formato personalizado combinando dígitos (`0`) com texto fixo entre aspas
(ex. `000"-"0000` para um telefone) — a mesma técnica que o Impressionador usa em 2.8, mas
explicada aqui a partir da lógica de "o que aparece" vs. "o que está guardado" *(C, msg0012)*.

### 2.8 Formatação personalizada (máscaras: CPF, CEP, telefone) `[I··]`

Além dos formatos prontos, `Ctrl+1` → Personalizado permite criar códigos próprios com `0`
representando "um dígito qualquer" e texto fixo entre aspas para símbolos que sempre aparecem:

- **Telefone**: `00000"-"0000` (5 dígitos, traço, 4 dígitos).
- **CPF**: `000"."000"."000"-"00` (3-3-3 pontuado, traço, 2 dígitos finais).
- **CEP**: `00000"-"000`.
- **Preenchimento de zero à esquerda** (ex. código de 3 dígitos): `000` — completa com zeros os
  números mais curtos (`64` vira `064`).

O ponto central: **digitar o CPF já formatado manualmente com pontos e traço faz o Excel
interpretá-lo como texto**, perdendo a capacidade de fazer contas com ele; a formatação
personalizada resolve isso mantendo o valor como número puro por trás da máscara visual
*(I, msg0041)*.

### 2.9 Pincel de formatação `[I··]`

Copia toda a formatação (cor, fonte, borda, tamanho) de uma célula para outra(s), sem repetir o
processo de formatação do zero. Um clique aplica a uma célula; duplo clique no pincel mantém a
ferramenta ativa para aplicar em várias células seguidas (sair com `Esc`). Também acionável só
pelo teclado: `Alt` (ativa legendas) → letra da guia Página Inicial → letra do pincel → depois
`Shift+seta` para estender a formatação, sem tocar no mouse *(I, msg0042)*.

### 2.10 Comentários e anotações nas células `[I·C·J]`

O Impressionador diferencia os dois recursos historicamente relacionados: **anotação** é uma nota
simples, sem thread de conversa; **comentário** é a evolução — permite resposta de outra pessoa
(puxa o nome do usuário logado), marcação de "resolvido", e fechar a thread quando o assunto
está encerrado. Em versões antigas do Excel, o que hoje é "anotação" se chamava "comentário" —
fonte de confusão de nomenclatura entre versões *(I, msg0039)*.

O Curso Completo cobre o mesmo recurso com um caso de uso aplicado: um comentário fixo,
explicando que a tabela de IMC vale só para adultos, e **mensagens de entrada** (Dados →
Validação de Dados → aba "Mensagem de Entrada") — um aviso que aparece automaticamente quando o
usuário seleciona a célula, útil para orientar o preenchimento correto (ex. "informe o peso em
quilogramas") antes mesmo de existir uma validação que bloqueie erro *(C, msg0043)*.

### 2.11 Inserir imagens, formas e hiperlinks `[·C·]`

Sequência de 3 aulas do Curso Completo, construindo um menu de navegação visual:

1. **Formas**: guia Inserir → Formas — inclui caixa de texto (texto flutuante sobre a planilha) e
   formas geométricas (ex. retângulo com canto cortado, usado como "aba" de menu). A guia
   contextual "Formatar" (só aparece com uma forma selecionada) permite preenchimento, contorno,
   e alinhamento entre múltiplas formas selecionadas (`Shift+clique` em cada uma) — incluindo
   "distribuir horizontalmente" para espaçamento uniforme *(C, msg0034)*.
2. **Imagens**: Inserir → Imagens Online permite buscar direto na internet, com filtro por
   licença Creative Commons (uso permitido). `Ctrl+X` na imagem seguido de "Colar Especial" →
   PNG/JPG converte o formato para um mais leve *(C, msg0035)*.
3. **Hiperlinks**: Inserir → Hyperlink, aplicável a uma forma, imagem ou célula — pode apontar
   para uma página web, outra planilha do mesmo arquivo, um novo documento ou e-mail. Usado para
   criar navegação entre planilhas (clicar em "Lançamentos" muda para a aba de lançamentos). Para
   editar o objeto depois de ter hyperlink (o clique normal aciona o link), usar botão direito em
   vez de clique simples *(C, msg0036)*.

### 2.12–2.17 Formatação Condicional `[I·C·J]`

Os três cursos convergem no conceito central — **formatar uma célula automaticamente quando uma
condição é atendida**, atualizando sozinha sempre que o valor muda — mas com progressões e
exemplos diferentes, fundidos abaixo por subtópico.

**2.12 — Regras de realce** `[I·C·J]`: dois passos sempre — selecionar o intervalo, depois Página
Inicial → Formatação Condicional. As regras "clássicas" (é igual a, maior que, menor que, entre)
comparam contra um valor fixo. Exemplos aplicados: pintar de amarelo toda célula com valor
"Nacional" numa coluna de origem de matéria-prima, e de vermelho a "Internacional" — regras
independentes por valor *(I, msg0049)*; o Curso Completo usa "Gerenciar Regras" como ponto de
entrada preferido (mais controle que os atalhos visuais) e aplica a mesma lógica a estoque
mínimo/máximo de uma empresa, referenciando o limite a partir de uma célula (não digitando o
valor fixo na regra) para a regra ficar paramétrica *(C, msg0039)*.

**2.13 — Primeiros/últimos** `[I··]`: regras baseadas em ranking, não em valor fixo — "10
maiores", "3 menores", "top 30%", "acima da média" (o Excel calcula a média sozinho e destaca
quem está acima). Aplicação: destacar produtos com menor estoque (risco de faltar) e maior
estoque (capital parado) *(I, msg0050)*.

**2.14 — Barras de dados e escalas de cor** `[I·C·]`: barra de dados preenche uma barra
proporcional ao valor da linha (o maior valor = barra cheia); escala de cor usa gradiente entre
duas ou três cores para indicar intensidade. Dica prática: "mostrar barra somente" (sem o número)
deixa a leitura mais rápida; combinar barra de dados com "classificar do maior para o menor" cria
um efeito de ranking visual *(I, msg0051)*. O Curso Completo aplica a mesma lógica com ícones de
bandeira/bolinha coloridos por faixa de valor (verde/amarelo/vermelho), inclusive separando a
bolinha do número em colunas diferentes para ficar mais organizado *(C, msg0040)*.

**2.15 — Conjuntos de ícones** `[I··]`: o mais usado é o "semáforo" (bolinha
verde/amarela/vermelha). Por padrão, o Excel divide por **porcentagem** (top 33% verde, meio 33%
amarelo, bottom 33% vermelho) — trocar para "Número" permite definir os limiares em valor
absoluto (ex. "verde a partir de 70 mil"), que é o que a maioria dos casos de negócio realmente
precisa *(I, msg0052)*.

**2.16 — Realçar a linha inteira** `[I··]`: para pintar a linha toda (não só a célula que
contém o critério), a regra precisa ser criada por **fórmula** ("Nova Regra" → "Usar uma fórmula
para determinar quais células devem ser formatadas"), referenciando a primeira linha do
intervalo com `$` travando só a coluna (ex. `$B2="Nacional"`) — esse é o primeiro contato do
aluno com trancamento parcial de referência, que só será formalizado no módulo 5 *(I, msg0053)*.

**2.17 — Formatação condicional com fórmulas** `[I··]`: a aplicação mais avançada do grupo —
comparar contra um valor que muda todo dia, como a função `HOJE()`, sem escrever essa comparação
em nenhuma célula visível. A lógica (`data_vencimento < HOJE()`) é primeiro validada numa coluna
auxiliar (retornando VERDADEIRO/FALSO), depois colada dentro da regra de fórmula, e a coluna
auxiliar é apagada — o resultado é um alerta de vencimento de boleto que se atualiza sozinho a
cada dia que a planilha é aberta *(I, msg0054)*.

---

## MÓDULO 3 — Atalhos e Produtividade 🟢

> O Impressionador é o único curso com capítulo dedicado (12 vídeos, progressivo). C e J tratam
> como aula única de revisão — fundidos ao final de cada bloco temático abaixo.

### 3.1 Por que usar atalhos / como incorporar o hábito `[I··]`

A recomendação do Impressionador para fixar atalhos: baixar a planilha de prática, anotar cada
atalho e o que ele faz numa lista física, e revisar essa lista antes de abrir o Excel nas
primeiras semanas — o ganho de produtividade é descrito como "o que outra pessoa faz em 20-30
minutos, você faz em 5-7" *(I, msg0019)*.

### 3.2 Navegação: `CTRL+SETA`, `CTRL+SHIFT+SETA` `[I··]`

`Ctrl+seta` pula da célula atual até a próxima "borda" de dados na direção escolhida: se a
sequência de células está preenchida, vai até a última preenchida; se há uma célula vazia no
meio, para ali; a partir de uma célula vazia, pula até a próxima preenchida. `Ctrl+seta`
repetido nas 4 direções é a forma mais rápida de descobrir o tamanho real de uma tabela sem usar
o scroll do mouse. `Ctrl+Shift+seta` faz o mesmo trajeto, mas **selecionando** tudo no caminho —
usado para aplicar negrito, cor ou borda a uma coluna/tabela inteira sem arrastar o mouse
*(I, msg0020)*. O João Paulo generaliza a mesma regra ("pula todas as células com o mesmo estado
— vazia ou preenchida — até encontrar uma diferente") e mostra a combinação `Ctrl+Shift+seta`
duas vezes (baixo, depois direita) para selecionar um bloco retangular inteiro de uma vez
*(J, msg0008)*.

### 3.3 `CTRL+T` (tabela estruturada) `[I··]`

Seleciona a tabela inteira (independente do número de linhas) num único atalho — alternativa mais
rápida que `Ctrl+Shift+seta` duas vezes. É também o primeiro passo do atalho `Ctrl+Alt+T`, que
formata a seleção como Tabela Estruturada (ver 3.6) *(I, msg0021)*.

### 3.4 Seleção: `CTRL+ESPAÇO`, `SHIFT+ESPAÇO` `[I··]`

`Ctrl+Espaço` seleciona a **coluna** inteira; `Shift+Espaço` seleciona a **linha** inteira —
regra de memorização dada em aula: "Ctrl começa com C de Coluna; Shift é o contrário, logo pega
Linha". Combinados com `Ctrl+Shift+mais` (inserir) e `Ctrl+menos` (excluir), permitem
inserir/excluir colunas e linhas inteiras sem tocar no mouse *(I, msg0022)*. O João Paulo mostra
a mesma combinação (`Ctrl`/`Shift` + `+`/`-`) com a variação de que, ao inserir com uma célula
apenas (não a linha/coluna inteira) selecionada, o Excel abre uma caixa perguntando se desloca
para a direita, para baixo, ou insere linha/coluna inteira — mais uma vez reforçando que "linha
inteira selecionada" e "célula selecionada" geram comportamentos diferentes no mesmo atalho
*(J, msg0008)*.

### 3.5 `CTRL+SHIFT+L` (filtro) `[I··]`

Liga/desliga o filtro automático no cabeçalho de uma tabela. Combinado com `Alt+seta para baixo`
(abre o menu suspenso do filtro na célula atual) e navegação por teclado dentro do menu, dá para
filtrar por um valor específico sem usar o mouse — útil para automações e para quem já domina o
fluxo completo. Cuidado citado: se o filtro já existir em outra coluna, `Ctrl+Shift+L` remove o
primeiro antes de aplicar o novo, ao invés de adicionar *(I, msg0023; reforçado em J, msg0008)*.

### 3.6 Navegação entre abas: `CTRL+PGUP/PGDN`, `CTRL+ALT+T` `[I··]`

`Ctrl+PageDown`/`Ctrl+PageUp` navegam entre as planilhas de uma pasta de trabalho sem usar o
mouse — essencial em arquivos com dezenas de abas (o Impressionador cita a rotina real numa
multinacional com planilhas de 20-30 abas). Em alguns teclados é necessário `Fn` junto.
`Ctrl+Alt+T` formata a seleção atual como Tabela Estruturada — abrindo também a guia contextual
"Design da Tabela", de onde se insere Segmentação de Dados (um filtro visual em botões, aplicável
a qualquer coluna da tabela) *(I, msg0024)*.

### 3.7 `CTRL+1` (formatar células) `[I··]`

Abre a janela completa de formatação (número, alinhamento, fonte, borda, preenchimento, proteção)
— usado sempre que a formatação necessária não está disponível nos botões rápidos da guia Página
Inicial, como nos casos de formato personalizado (ver 2.8) *(I, msg0025)*.

### 3.8 Colar especial por atalho: `ALT+C+V+V`, `ALT+C+V+T` `[I··]`

`Ctrl+C`/`Ctrl+V` normal leva **valor + formatação + fórmula**. Quando se quer só o resultado
numérico (sem arrastar a fórmula nem a formatação de origem), o atalho sequencial `Alt, C, V, V`
("colar valores") resolve; `Alt, C, V, T` cola **transposto** — troca linhas por colunas,
equivalente a "Colar Especial → Transpor" pelo mouse *(I, msg0026)*.

### 3.9 O atalho `ALT` (navegação pela faixa de opções) `[I··]`

Apertar `Alt` uma vez revela letras/números sobre cada guia e ferramenta ("legendas") — a partir
daí, qualquer ação da faixa de opções pode ser feita só com o teclado, seguindo a sequência de
letras (ex.: `Alt, C, R` para preenchimento na guia Página Inicial). A recomendação prática: só
vale memorizar a sequência de uma ação que se repete com frequência no dia a dia — não é
produtivo tentar decorar tudo *(I, msg0027)*.

### 3.10 `CTRL+E` (preenchimento relâmpago) `[I··]`

Reconhece um padrão a partir de 2-3 exemplos digitados manualmente (ex.: extrair sobrenome,
combinar nome+sobrenome num e-mail padronizado) e replica automaticamente para o resto da coluna
— é o mesmo motor da ferramenta "Preenchimento Relâmpago" (guia Dados), só que acionado via
atalho. Atalho relacionado no mesmo vídeo: `F2` entra em modo de edição da célula (ou da fórmula)
sem precisar clicar na barra de fórmulas *(I, msg0028)*.

### 3.11 Data e hora: `CTRL+;`, `CTRL+SHIFT+;` `[I··]`

`Ctrl+;` insere a data atual; `Ctrl+Shift+;` insere a hora atual — usados juntos para registrar
"última atualização" numa planilha compartilhada entre várias pessoas, sem depender de fórmula
volátil. `Shift+Espaço` + arrastar (ao invés de clicar e arrastar puro) permite mover uma linha
inteira para **entre** duas outras linhas, em vez de sobrescrever o destino *(I, msg0029)*.

### 3.12 Teclas de atalho essenciais (visão geral) `[·C·J]`

O Curso Completo resume o mesmo princípio de forma mais simples, voltado a quem está começando:
apertar `Alt` (ou passar o mouse sobre um botão) revela o atalho correspondente — não é preciso
decorar, a familiaridade vem com a prática *(C, msg0021)*. O João Paulo cobre um conjunto
próprio, com foco no dia a dia:

- **Localizar e Substituir** (`Ctrl+L`): localizar um valor específico numa base grande, com
  opções de diferenciar maiúsculas/minúsculas, coincidir célula inteira, pesquisar por
  fórmula/valor/comentário, e substituir em massa. Alerta prático: um espaço extra digitado no
  final de um valor ("João " vs. "João") quebra a correspondência exata — cuidado ao digitar
  dados que serão pesquisados depois *(J, msg0008)*.
- **Definição de Nomes**: dar um nome a uma célula ou intervalo (guia Fórmulas → Definir Nome)
  permite referenciá-lo por nome em vez de endereço (`ano` em vez de `C4`) — deixa fórmulas mais
  legíveis e fáceis de montar. O Excel rejeita nomes com espaço ou caracteres especiais
  *(J, msg0008)*.
