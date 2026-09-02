# ANÁLISE DE DADOS — Ferramentas: Excel, Python (Pandas) e Visualização

> **Nota de metodologia:** quatro cursos consolidados até agora — **Formação Analista de Dados-Asimov** (#6, Matplotlib/Seaborn), **Python para Análise de Dados-Bruce Fonseca** (#7, Pandas/DataFrames), **Preditiva Analytics** (#8, panorama de ferramentas + Excel + overview de Python) e **Alura - Python/Data Science-OCI** (#9, Seaborn avançado + manipulação de DataFrame + teste de hipótese num projeto de exploração real). Onde 2+ cursos cobrem o mesmo conceito, fundido numa explicação só: a base de Pandas (`read_csv`, `head`/`tail`, `describe`/`dtypes`) veio de #7+#8; `rename`/`unique`/`map` (limpeza e tradução de colunas/categorias) vieram de #9 e foram incorporados à mesma Parte 2 por serem a continuação natural do mesmo fluxo de exploração. O Seaborn de #9 (scatterplot, relplot, lmplot) complementa — não repete — o Seaborn já citado em #6 (que ficou só em distribuição/categórico): juntos cobrem visualização relacional e distribuição/categórica, sem sobreposição real entre si. Panorama de ferramentas e Excel (#8) seguem exclusivos, nas Partes 0 e 3.
>
> **Parte 5 (teste de hipótese) é enriquecida com material externo, não só a transcrição**: o curso #9 chega até um teste de hipótese específico (Mann-Whitney/ranksums) aplicado a um caso concreto, sem contextualizar onde esse teste se encaixa entre as alternativas disponíveis. Para isso, essa seção incorpora 3 repositórios do GitHub pesquisados especificamente para complementar o assunto — do nível básico (t-test/chi-quadrado/ANOVA paramétricos) ao avançado (testes de permutação, A/B testing bayesiano, bandits) — permitindo posicionar o que o curso ensinou dentro de um mapa mais completo da área, não como um teste isolado e arbitrário.

---

## Parte 0 — Panorama: qual ferramenta aprender para analisar dados?

*(fonte: Preditiva Analytics — sem equivalente nos outros 2 cursos)*

Antes de entrar em qualquer ferramenta específica, vale a pergunta que todo iniciante faz: "preciso aprender Python? Ou Power BI? Excel já não está obsoleto?" O mercado de ferramentas de dados é enorme (infraestrutura, BI, machine learning, frameworks) — tentar aprender tudo é uma meta inalcançável e gera ansiedade à toa. Existe, porém, um conjunto pequeno de ferramentas centrais que vale aprender com profundidade:

- **Excel** — planilha eletrônica, presente em praticamente toda empresa.
- **SQL** — linguagem de consulta para extrair e manipular dados de um repositório/banco.
- **Power BI** (ou similar) — ferramenta de visualização para construir e distribuir painéis.
- **Python** — linguagem de programação que, via pacotes como Pandas/Matplotlib/Seaborn/Scikit-learn, também se tornou ferramenta de análise e ciência de dados.

Essas ferramentas também se dividem numa categoria mais ampla: **no-code / low-code** (Excel, Power BI, KNIME — pouca ou nenhuma programação) vs. **ferramentas que dependem de código** (Python, R, SQL, Spark). Não existe "a ferramenta certa" universal — a escolha depende do contexto: tempo disponível, familiaridade, o que a empresa já usa/permite instalar. Entender os **fundamentos da técnica de análise** (não decorar uma ferramenta específica) é o que permite migrar entre ferramentas com facilidade quando o cenário muda.

---

## Parte 1 — Visualização de dados com Matplotlib e Seaborn

*(fonte: Formação Analista de Dados-Asimov)*

### Matplotlib: os dois modos de uso

O Matplotlib é a biblioteca de visualização mais antiga do Python (mais de 20 anos) e serve de base para outras bibliotecas mais recentes, como o Seaborn. Existem duas formas de usá-lo:

**Modo rápido (`plt.plot`)** — direto, pouco customizável, ótimo para visualizar um dado rapidamente sem se preocupar com estrutura:

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 5, 11)
y = x ** 2

plt.plot(x, y, color='red')
plt.xlabel('eixo x')
plt.ylabel('eixo y')
plt.title('título do gráfico')
```

Por trás dessa chamada simples, o Matplotlib sempre cria dois elementos internamente: uma **figure** (uma "caixa" invisível que contém tudo) e um **eixo** (axes) dentro dela, onde os dados de fato são plotados — os dados pertencem ao eixo, não à figure.

**Modo orientado a objetos** — mais verboso, mas dá controle total sobre o posicionamento e permite múltiplos gráficos dentro da mesma figure:

```python
fig = plt.figure()
ax1 = fig.add_axes([0.1, 0.1, 0.8, 0.8])  # [esquerda, baixo, largura, altura] — tudo em % (0 a 1)
ax1.plot(x, y, color='blue')
ax1.set_xlabel('eixo x')
ax1.set_ylabel('eixo y')
ax1.set_title('título')

ax2 = fig.add_axes([0.5, 0.5, 0.4, 0.3])  # segundo eixo, menor, sobreposto ao primeiro
ax2.plot(y, x, 'g*--')
```

Os quatro valores da lista em `add_axes` são sempre percentuais (0 a 1) em relação ao tamanho da figure: posição a partir da esquerda, posição a partir de baixo, largura, altura.

### Subplots

`plt.subplot(linhas, colunas, índice)` (sem "s" no final) cria múltiplos eixos organizados em grade dentro da mesma figure, indexados a partir de 1 — útil para colocar vários gráficos lado a lado ou empilhados de forma simples, sem precisar calcular posições manualmente como no modo orientado a objetos.

### Seaborn: por que ele existe, e o que ele resolve que o Matplotlib não resolve

*(fusão: Formação Analista de Dados-Asimov, plots de distribuição/categóricos + Alura-Data Science-OCI, plots relacionais — complementares entre si, cada curso cobriu uma família de gráficos diferente)*

Construído sobre o Matplotlib, o **Seaborn** é uma biblioteca (`import seaborn as sns`, por convenção) pensada especificamente para trabalhar com DataFrames em alto nível — diferente do Matplotlib, que surgiu **dez anos antes do Pandas** e por isso não foi desenhado nativamente para esse formato. Isso significa gerar visualizações estatísticas sofisticadas com bem menos código do que o equivalente em Matplotlib puro.

O Seaborn cobre três famílias principais de gráfico, dependendo do que se quer investigar:

- **Distribuição** (histograma, densidade) — como uma variável numérica se distribui sozinha.
- **Categóricos** — comparar uma métrica entre categorias diferentes.
- **Relacionais** — como duas variáveis numéricas se relacionam entre si:

```python
import seaborn as sns

# scatterplot: dispersão simples entre 2 variáveis
sns.scatterplot(x='valor_da_conta', y='gorjeta', data=gorjetas)

# relplot com kind='line': mesma relação, mas conectada em linha
sns.relplot(x='valor_da_conta', y='porcentagem', data=gorjetas, kind='line')

# lmplot: adiciona a linha de regressão/tendência por cima da dispersão
sns.lmplot(x='valor_da_conta', y='porcentagem', data=gorjetas)
```

Antes de confiar visualmente num gráfico de dispersão, vale confirmar que a base não tem valores nulos escondendo o padrão real — `df.shape[0]` dá o total de linhas, `df['coluna'].count()` conta quantos valores não-nulos existem em cada coluna; se os dois números baterem, a base está completa.

---

## Parte 2 — Manipulação de dados com Pandas (DataFrames)

*(fusão: Python para Análise de Dados-Bruce Fonseca + Preditiva Analytics — os dois cursos ensinam a mesma base de Pandas; a explicação abaixo funde os dois em vez de repetir)*

### O que é um DataFrame, e como importar dados

Um **DataFrame** é a estrutura de dados central do Pandas: bidimensional (linhas e colunas), parecida com uma planilha do Excel, mas manipulada por código em vez de clique. Para importar um CSV:

```python
import pandas as pd

dados = pd.read_csv('caminho/arquivo.csv')
```

Se o Pandas não reconhecer automaticamente o delimitador do arquivo (comum em arquivos exportados fora do padrão vírgula), o resultado vem com tudo numa coluna só, sem sentido — nesse caso, é preciso informar explicitamente o separador:

```python
dados = pd.read_csv('caminho/arquivo.csv', sep=';')
```

O Pandas também tem funções equivalentes para outras origens (`read_excel`, `read_json`, `read_html`) — todas compartilham uma lógica parecida de parâmetros (caminho, delimitador, cabeçalho), então entender o padrão geral de importação é mais produtivo do que decorar parâmetro por parâmetro de cada função.

### Confirmando o tipo e explorando a estrutura

Um DataFrame com uma única coluna pode ser confundido com uma **Series** (estrutura unidimensional do Pandas, com funções diferentes) — vale checar explicitamente quando a origem não é clara:

```python
type(dados)         # confirma se é DataFrame ou Series
dados.dtypes         # tipo de dado de cada coluna — texto/não reconhecido aparece como 'object'
dados.columns        # lista todas as colunas
dados.head()          # primeiras 5 linhas (padrão) — dados.head(10) para mais
dados.tail()          # últimas 5 linhas — mesmo parâmetro numérico
dados.describe()      # estatística descritiva (média, desvio, min/max, quartis) de todas as colunas numéricas de uma vez — equivalente a calcular manualmente no Excel célula por célula
```

Todo DataFrame tem um **índice implícito** (a numeração à esquerda), visível nesses recortes. Assim como no Excel, texto ou qualquer valor não reconhecido automaticamente (ex: uma data não identificada como tal) aparece como tipo `object` — nesses casos, é preciso converter manualmente para o tipo correto (ex: `datetime`).

### Limpando e traduzindo colunas e categorias

*(fonte: Alura-Data Science-OCI — sem equivalente em #7/#8, que não cobrem essa etapa de limpeza)*

Depois de importado, nem sempre o DataFrame chega com nomes de coluna ou valores no formato que faz sentido para a análise (ex: colunas em inglês, categorias abreviadas). Antes de renomear ou traduzir qualquer coisa, vale avaliar se isso é realmente relevante para a análise em questão — não é um passo automático obrigatório.

**Renomear colunas** com um dicionário `{nome_antigo: nome_novo}`:

```python
gorjetas = dados.rename(columns={
    'total_bill': 'valor_da_conta',
    'tip': 'gorjeta',
    'day': 'dia_da_semana',
})
```

**Descobrir os valores únicos de uma coluna categórica** antes de decidir como traduzi-los:

```python
gorjetas['dia_da_semana'].unique()   # ex: array(['Sun', 'Sat', 'Thur', 'Fri'])
```

**Traduzir/recodificar os valores** com `.map()` e um dicionário — e é preciso **reatribuir o resultado de volta à coluna** (`.map()` sozinho não altera o DataFrame original, só retorna uma cópia transformada):

```python
dias = {'Sun': 'domingo', 'Sat': 'sábado', 'Thur': 'quinta', 'Fri': 'sexta'}
gorjetas['dia_da_semana'] = gorjetas['dia_da_semana'].map(dias)
```

### Tabela dinâmica com `pivot_table`

O Pandas reproduz o que se faz com tabela dinâmica no Excel (ver Parte 3), via `pd.pivot_table`:

```python
pd.pivot_table(
    dados,
    index='estado_civil',   # coluna que vira as linhas da tabela resultante
    columns='sexo',         # coluna que vira as colunas da tabela resultante
    values='nome',          # coluna sobre a qual a agregação será calculada
    aggfunc='count',        # função de agregação: count, sum, mean, etc.
)
```

### Ambiente de trabalho: por que Jupyter Notebook

Python "puro" roda no terminal (tela preta) — funcional, mas pouco amigável para quem vem de áreas de negócio, sem background de TI (perfil comum de analistas/cientistas de dados). O **Jupyter Notebook** (local, ou via Jupyter Lab) resolve isso: um documento com células que alternam entre texto formatado e código executável, mostrando o resultado (inclusive gráficos) logo abaixo de cada célula — mais parecido com um documento do Word "inteligente" do que com um terminal. Existe também o **Google Colab**, a versão do Jupyter Notebook rodando na nuvem via conta Google, sem precisar instalar nada localmente.

---

## Parte 3 — Excel para Análise de Dados

*(fusão: Preditiva Analytics, análise/tabela dinâmica + Curso Completo de Excel, fundamentos de interface/formatação + Excel genérico-DevWorldHub, guias e atalhos de navegação — complementares, não redundantes: cada fonte cobre uma camada diferente, da interface básica até a técnica de análise)*

> **Nota de qualidade de dado:** o vídeo idx012 do canal "Excel genérico" (título "Nomenclaturas") continha, na prática, uma aula de **Word** sobre hifenização — mismatch entre título e áudio, provável erro de indexação do canal agregador (@DevWorldHub). Esse arquivo foi descartado da síntese; o restante do lote (idx013-021) foi conferido e é conteúdo de Excel genuíno.

### Fundamentos da interface — antes de analisar, é preciso saber onde as coisas ficam

*(fonte: Curso Completo de Excel — nível "primeiro contato", sem equivalente nos outros cursos, que já assumem essa base pronta)*

O Excel é um aplicativo de **planilhas eletrônicas**: cada arquivo é uma **pasta de trabalho**, que pode conter várias **planilhas** (também chamadas de guias ou abas — visíveis nas abas na parte inferior da tela). Dentro de cada planilha, os dados vivem numa grade de **células**, e cada célula tem um **endereço** único formado por uma letra (coluna) e um número (linha) — ex: `B3` é a célula na coluna B, linha 3. Esse endereçamento é a base de tudo no Excel: fórmulas, referências entre células e funções (Parte 3, seções seguintes) sempre operam sobre esses endereços.

No topo da tela fica a **Faixa de Opções** (*ribbon*), organizada em abas temáticas (Página Inicial, Inserir, Layout da Página, etc.) — cada aba agrupa os comandos relacionados àquele tipo de tarefa. Passar o mouse sobre qualquer botão sem clicar mostra uma dica rápida do que ele faz, útil para explorar a interface sem precisar decorar tudo de antemão. A guia **Página Inicial**, especificamente, concentra os grupos de formatação mais usados no dia a dia: Área de Transferência, Fonte, Alinhamento, Número, Estilos, Células e Edição.

**Limites da planilha (bom saber de cor)**: uma planilha do Excel tem **1.048.576 linhas** e vai até a coluna **XFD** — não é preciso decorar isso na prática, mas ajuda a entender por que uma tabela "parece infinita" ao rolar para baixo sem querer.

### Navegação por atalho: substituindo o mouse pelo teclado

*(fonte: Excel genérico-DevWorldHub)*

Alguns atalhos de teclado aceleram bastante o trabalho numa planilha grande, evitando o scroll manual do mouse:

- **`Ctrl` + seta (↓ ↑ ← →)**: pula direto para a borda do bloco de células preenchidas na direção escolhida — se as células estão todas preenchidas em sequência, vai até a última; se há uma célula vazia no meio, para nela; se a célula atual já está vazia, pula para a próxima célula preenchida. É a forma rápida de descobrir "onde minha tabela termina" sem rolar manualmente.
- **`Ctrl + Shift` + seta**: mesma lógica de navegação do atalho acima, mas **selecionando** tudo no caminho — útil para marcar uma coluna ou linha inteira de dados de uma vez (ex: para aplicar negrito ou cor de fundo em todos os valores de uma coluna sem arrastar o mouse).
- **`Ctrl + N`**: negrito (equivalente ao clique no botão de negrito na guia Página Inicial).
- **`Ctrl + Shift + L`**: ativa/desativa o filtro automático de uma tabela (o mesmo recurso de filtro usado em análise exploratória, complementar à tabela dinâmica).

**Formatação básica** — o conjunto de ajustes visuais que tornam uma planilha legível antes mesmo de qualquer análise:
- **Fonte**: tipo, tamanho, negrito/itálico, aplicados pela caixa de fonte na aba Página Inicial.
- **Alinhamento**: horizontal (esquerda/centro/direita) e vertical (topo/meio/base) — importante quando uma linha fica mais alta que o texto (ex: por causa de quebra automática de linha), porque sem alinhar ao meio o texto some encostado embaixo.
- **Largura de coluna automática**: clicar duas vezes na borda direita do cabeçalho da coluna ajusta a largura ao conteúdo — evita o problema de números aparecerem como uma sequência de `#` (sinal de que a coluna está estreita demais para exibir o valor).
- **Formato de número**: uma caixa dedicada (Geral, Número, Moeda, Contábil, Data, Hora, Porcentagem...) padroniza como valores numéricos são exibidos — ex: **Moeda** exibe o símbolo (R$) colado ao número, enquanto **Contábil** alinha o símbolo à esquerda da célula e os números à direita, dando uma aparência mais organizada em colunas de valores monetários.
- **Cor de preenchimento e cor de fonte**: usadas tanto por estética quanto para destacar visualmente categorias (ex: alternar cores entre linhas de uma tabela) — mais à frente no aprendizado de Excel, esse alternar de cor costuma ser automatizado (formatação condicional ou estilo de tabela, ver adiante), em vez de aplicado célula por célula manualmente.

### Tabela dinâmica: o principal recurso de análise no Excel

Selecionando a base de dados e inserindo uma **Tabela Dinâmica** (Inserir → Tabela Dinâmica), o Excel oferece 4 quadrantes para arrastar as colunas: **Filtros**, **Colunas**, **Linhas** e **Valores**. Ao colocar uma coluna categórica em Linhas e uma numérica em Valores, a tabela aplica automaticamente uma medida-resumo (soma, por padrão — trocável para média, contagem, mín/máx, desvio-padrão via clique direito → Configurações do Campo de Valor). É o equivalente direto do `pivot_table` do Pandas (Parte 2) e do `GROUP BY` em SQL.

Colocar uma segunda variável categórica no quadrante de Colunas cria um cruzamento (ex: formação × saiu-da-empresa), permitindo comparar uma métrica entre grupos lado a lado — é assim que hipóteses de negócio começam a aparecer durante a exploração (ex: "será que quem tem salário menor sai mais da empresa?").

### Criando variáveis derivadas com fórmulas (a função `SE`)

Para transformar uma coluna de texto (`"Sim"`/`"Não"`) numa coluna numérica (`1`/`0`) — útil porque números permitem contagem/soma direto na tabela dinâmica — usa-se a função `SE` (equivalente ao `IF` em inglês):

```
=SE(A2="Sim"; 1; 0)
```

A sintaxe de uma fórmula (aqui, `SE(teste_lógico; valor_se_verdadeiro; valor_se_falso)`) segue a mesma lógica de qualquer linguagem de programação: é a forma exata que a ferramenta espera para interpretar a instrução. Arrastando a fórmula para as células abaixo, o Excel ajusta automaticamente a referência de célula (a menos que seja "travada" explicitamente) — assim a mesma lógica se aplica a toda a coluna de uma vez.

### Gráficos analíticos nativos

Com a base selecionada, Inserir → Histograma gera automaticamente a distribuição de uma variável numérica em faixas (bins) — a largura de cada faixa é ajustável em Formatar Série de Dados → Compartimentos → Largura. O mesmo menu oferece boxplot, dispersão e outros gráficos estatísticos padrão — nativos no Excel, diferente do Power BI, onde alguns desses gráficos (ex: boxplot) exigem baixar um visual externo do Marketplace.

### Referências de célula: relativa, entre abas, e o que muda ao copiar/colar vs. arrastar

*(fonte: O Curso Completo Microsoft Excel-João Paulo de Lira — pré-requisito conceitual para entender por que o Colar Especial, adiante, existe)*

Toda fórmula que referencia outra célula (ex: `=E2+E3`) guarda essa referência de forma **relativa** por padrão: ao copiar a fórmula e colar em outra célula, o Excel desloca a referência na mesma direção e distância do deslocamento da célula — copiar uma fórmula da linha 9 para a linha 10 faz `E9` virar `E10` automaticamente. É esse comportamento que permite escrever uma fórmula uma vez e replicá-la por milhares de linhas sem reescrever nada manualmente (o equivalente, em espírito, a aplicar uma operação vetorizada a uma coluna inteira de um DataFrame do Pandas, Parte 2).

Duas exceções importantes a essa regra:
- **Arrastar a célula pela borda** (cursor vira uma cruz preta ao passar na borda da seleção) move o conteúdo **sem** alterar a referência — diferente de copiar e colar, que sempre desloca a referência.
- **Referenciar outra planilha/aba** usa a sintaxe `NomeDaAba!Célula` (ex: `Cálculos!D4`) — se o nome da aba não for incluído na fórmula, copiar a célula para outra aba faz a referência apontar para a aba de destino, não para a aba original, um erro comum de quem está começando.

### Colar Especial: produtividade em massa (versão completa)

*(fusão: Preditiva Analytics, uso básico + O Curso Completo Microsoft Excel-João Paulo de Lira, catálogo completo de opções — o segundo curso detalha cada variante que o primeiro só usa de passagem)*

O recurso **Colar Especial** (clique direito → Colar Especial, ou `Ctrl+Alt+V`) separa o que uma célula carrega em várias camadas independentes — valor, fórmula, formatação, largura de coluna, vínculo — e permite colar só a camada desejada, em vez de tudo de uma vez (o comportamento do `Ctrl+V` normal). Principais variantes:

- **Fórmulas** — cola só a fórmula (com a referência ajustada relativamente), sem a formatação de número da célula de origem.
- **Valores** — cola o resultado já calculado da fórmula, sem a fórmula em si — "congela" o número, útil quando não se quer mais que a célula recalcule (ex: depois de gerar números aleatórios com uma função, fixar o valor sorteado).
- **Formatos** — cola só a aparência visual (cor, borda, fonte), sem alterar o conteúdo da célula de destino.
- **Manter largura da coluna original** — replica a largura de coluna, não só o conteúdo — útil ao copiar uma tabela inteira para outra área.
- **Transpor** — já visto na Parte 3 acima: linha vira coluna, coluna vira linha.
- **Vínculo** — em vez de copiar o valor, cria uma referência viva à célula de origem (equivalente a digitar manualmente `=CélulaOrigem`) — a célula de destino sempre reflete o valor atual da origem.
- **Imagem** / **Imagem com vínculo** — cola uma "foto" estática das células (útil para relatórios em que ninguém deve editar os números), ou uma imagem que se atualiza automaticamente se o intervalo original mudar — bom para painéis de apresentação.
- **Operação (somar/subtrair/multiplicar/dividir)** — em vez de sobrescrever o valor de destino, combina-o matematicamente com o valor copiado (ex: colar "multiplicando por 100" em um intervalo inteiro de uma vez, sem escrever `*100` em cada célula manualmente).

### Preparação de dados: técnicas complementares

*(fonte: O Curso Completo Microsoft Excel-João Paulo de Lira, exceto onde indicado)*

- **Separação de texto em colunas** — trata dados colados de fontes externas (e-mail, sistemas) que chegam como texto único e precisam virar colunas separadas.
- **Formatação condicional** — aplica cor/destaque a células conforme regras baseadas no valor.
- **Validação de dados** — restringe o que pode ser digitado numa célula (evita erro de digitação/entrada inválida).

### Macros: automatizando tarefas repetitivas sem programar

O Excel tem um **gravador de macros** (aba Desenvolvedor → Gravar Macro) que grava, passo a passo, toda ação feita na planilha (selecionar célula, digitar valor, formatar) e permite reproduzir essa sequência inteira com um clique — sem precisar aprender VBA (a linguagem de programação por trás das macros) para casos simples. É o equivalente, em espírito, a um script que automatiza uma tarefa repetitiva — só que gravado por demonstração em vez de escrito como código.

Duas formas de gravação, com implicações bem diferentes:
- **Referência absoluta (padrão)**: a macro grava *células específicas* (ex: "escreva em B1", "depois em J2") — reproduzir a macro sempre edita exatamente essas mesmas células, não importa onde o cursor esteja quando a macro roda.
- **Referência relativa** (ativada em Desenvolvedor → Usar Referências Relativas): a macro grava *deslocamentos* a partir da célula selecionada no momento em que a macro começa a rodar (ex: "escreva na célula atual, depois na célula abaixo") — essencial para construir, por exemplo, um formulário de cadastro reutilizável que sempre insere uma nova linha no fim de uma tabela, em vez de sempre sobrescrever a mesma linha fixa.

Um padrão prático combinando os dois conceitos: usar `Ctrl` + seta (o mesmo atalho de navegação da seção de atalhos, acima) dentro da gravação da macro para localizar dinamicamente "a última linha preenchida da tabela" antes de colar um novo registro — isso permite que a macro se adapte ao tamanho atual da tabela, em vez de mirar numa linha fixa. Macros também podem ser atribuídas a um botão/forma desenhado na planilha (clique direito → Atribuir Macro), transformando a automação num clique único para o usuário final, sem exigir que ele acesse o menu de macros diretamente.

## Parte 4 — Análise exploratória aplicada: comparando grupos dentro de um DataFrame

*(fonte: Alura-Data Science-OCI — continuação do projeto de gorjetas já apresentado nas Partes 1 e 2)*

Depois de montar e limpar a base (Parte 2), a exploração segue um roteiro repetível para investigar se uma variável categórica influencia uma variável numérica — no caso do curso, "pedir sobremesa influencia o valor da gorjeta?" e "o dia da semana influencia o valor da conta/gorjeta?". O roteiro é sempre o mesmo, independente da pergunta:

**1. Descrever cada grupo separadamente com `.describe()`**, usando indexação booleana para isolar cada grupo:

```python
gorjetas[gorjetas.sobremesa == 'sim'].describe()
gorjetas[gorjetas.sobremesa == 'não'].describe()
```

Comparando as duas tabelas resultantes (contagem, média, desvio-padrão, mín/máx) já dá uma primeira noção — mas números sozinhos escondem a forma da distribuição, por isso o próximo passo é sempre visual.

**2. Visualizar a comparação entre grupos com Seaborn**, usando os parâmetros `hue` (cor por categoria, no mesmo gráfico) e `col` (um gráfico separado por categoria, lado a lado) — ambos aceitos por `relplot`, `lmplot` e outros construtores de alto nível do Seaborn:

```python
sns.catplot(x='sobremesa', y='gorjeta', data=gorjetas)               # dispersão categórica simples

sns.relplot(x='valor_da_conta', y='gorjeta', hue='sobremesa', data=gorjetas)   # mesma cor por categoria
sns.relplot(x='valor_da_conta', y='gorjeta', col='sobremesa', data=gorjetas)   # um gráfico por categoria

sns.lmplot(x='valor_da_conta', y='gorjeta', col='sobremesa', hue='sobremesa', data=gorjetas)  # com linha de tendência
```

Uma diferença visual entre grupos é evidência de que **pode** haver diferença real, mas não é prova — para "bater o martelo", como diz o curso, é preciso um teste estatístico formal (Parte 5).

**3. Repetir o mesmo roteiro para outras variáveis categóricas** (ex: dia da semana) usando `.unique()` para primeiro listar as categorias existentes, depois os mesmos gráficos comparativos — o padrão de investigação é idêntico, só muda a coluna categórica de interesse.

---

## Parte 5 — Teste de hipótese: do teste que o curso usou até o mapa completo da área

*(fusão: Alura-Data Science-OCI, aplicação prática + pesquisa em 3 repositórios do GitHub, para contextualizar o teste usado dentro do panorama de testes disponíveis — ver fontes ao final da seção)*

### O que o curso #9 fez, na prática

Depois de observar visualmente uma diferença entre "quem pediu sobremesa" e "quem não pediu" (Parte 4), o curso formaliza a pergunta como um teste de hipótese:

- **Hipótese nula (H₀)**: a distribuição da taxa de gorjeta é a mesma nos dois grupos (a diferença visual é só ruído amostral).
- **Hipótese alternativa (H₁)**: a distribuição é diferente entre os grupos.

```python
from scipy.stats import ranksums

sobremesa = gorjetas.query("sobremesa == 'sim'").porcentagem
sem_sobremesa = gorjetas.query("sobremesa == 'não'").porcentagem

r = ranksums(sobremesa, sem_sobremesa)
print('p-valor: {}'.format(r.pvalue))   # 0.052
```

`DataFrame.query()` é uma forma alternativa de filtrar linhas por uma expressão em string, equivalente à indexação booleana (`gorjetas[gorjetas.sobremesa == 'sim']`) já usada na Parte 4 — mais legível quando a condição fica complexa. `ranksums` implementa o **teste de Wilcoxon-Mann-Whitney**, que compara as distribuições de dois grupos independentes **sem assumir que os dados seguem distribuição normal** (por isso é chamado de teste **não-paramétrico**) — decisão sensata aqui, já que uma amostra de gorjetas não tem motivo para ser normalmente distribuída.

**Resultado**: p-valor = 0,052. Como a convenção do curso (herdada da disciplina de Estatística anterior) usa o limiar de significância de 0,05, e 0,052 > 0,05, **a hipótese nula não é rejeitada** — a diferença visual observada não é estatisticamente significativa o suficiente para afirmar que pedir sobremesa de fato altera a gorjeta nessa amostra. É um resultado no limite (0,052 está bem perto de 0,05), o que ilustra bem por que o limiar de significância é uma convenção, não uma verdade absoluta — o mesmo dado poderia levar à conclusão oposta com outro limiar comum (ex: 0,10).

### Onde esse teste se encaixa: o mapa completo de teste de hipótese

O `ranksums`/Mann-Whitney é só uma ferramenta dentro de uma família bem maior de testes — qual usar depende do tipo de dado, de quantos grupos, e se a normalidade pode ser assumida. Para montar esse mapa, além do curso, foram consultados três repositórios do GitHub, escolhidos por profundidade e reconhecimento (número de estrelas), cobrindo do nível básico ao avançado:

**Nível básico — testes paramétricos clássicos**
[`tirthajyoti/Stats-Maths-with-Python`](https://github.com/tirthajyoti/Stats-Maths-with-Python) (~1k estrelas) reúne notebooks introdutórios de hipótese, incluindo `Intro_Hypothesis_Testing.ipynb` e `Comparing_means_ANOVA.ipynb`. É o ponto de entrada natural para quem quer entender, antes do não-paramétrico usado no curso, os testes **paramétricos** equivalentes:
- **Teste t** (`t-test`) — compara a média de dois grupos, assumindo distribuição aproximadamente normal. É o "equivalente paramétrico" direto do `ranksums`: se a amostra de gorjetas fosse grande o suficiente e razoavelmente normal, um teste t seria a alternativa natural ao Mann-Whitney usado no curso.
- **Qui-quadrado (chi-square)** — testa associação entre duas variáveis **categóricas** (diferente do caso do curso, que compara uma numérica entre categorias). Seria o teste certo, por exemplo, para perguntar "pedir sobremesa está associado ao dia da semana?" (duas categóricas), em vez de "influencia o valor da gorjeta?" (categórica × numérica).
- **ANOVA** — generaliza o teste t para **3 ou mais grupos** de uma vez (o curso só comparou 2 grupos — sim/não sobremesa; para comparar os 4 dias da semana simultaneamente, ANOVA seria o teste certo, não repetir o teste par a par).

**Nível intermediário — testes de permutação/reamostragem (sem assumir distribuição nenhuma)**
[`AllenDowney/ThinkStats2`](https://github.com/AllenDowney/ThinkStats2) (~4,2k estrelas, repositório do livro *Think Stats*, referência amplamente reconhecida em estatística com Python) ensina uma abordagem ainda mais geral que o próprio `ranksums`: ao invés de depender de uma fórmula fechada por teste, o **teste de permutação** simula a hipótese nula diretamente — embaralha os rótulos de grupo repetidamente, recalcula a estatística de interesse a cada embaralhamento, e verifica quão extremo o valor observado é frente a essa distribuição simulada:

```python
class HypothesisTest:
    def TestStatistic(self, data):   # estatística que resume a diferença entre grupos
        ...
    def RunModel(self):              # embaralha os dados sob H0 e retorna uma amostra simulada
        ...
    def PValue(self, iters=1000):
        # conta em quantas simulações a estatística simulada é >= a observada
        ...
```

Essa ideia generaliza o que o curso fez de forma implícita (usando a fórmula pronta do `ranksums`) — entender o princípio por trás (simular H₀ e comparar) ajuda a saber *por que* um teste não-paramétrico não exige suposição de normalidade: ele não depende de uma fórmula matemática fechada que assuma uma distribuição, só da própria reamostragem dos dados observados.

**Nível avançado — A/B testing bayesiano e bandits**
[`lazyprogrammer/machine_learning_examples`](https://github.com/lazyprogrammer/machine_learning_examples) (~8,9k estrelas), na pasta `ab_testing/`, cobre o espectro completo de A/B testing usado na indústria — do clássico (`ttest.py`, `chisquare.py`) até abordagens bem mais avançadas que o teste único do curso:
- **Testes bayesianos** (`bayesian_starter.py`, `bayesian_bandit.py`) — em vez de um único p-valor binário (rejeita/não rejeita H₀), a abordagem bayesiana estima uma **distribuição de probabilidade** para a diferença entre grupos, respondendo diretamente "qual a probabilidade de o grupo A ser melhor que o B, e por quanto" — mais informativo que só "significativo ou não".
- **Bandits multi-braço** (`epsilon_greedy.py`, `ucb1.py`, `optimistic.py`) — o passo seguinte ao A/B testing tradicional: em vez de rodar o teste até o fim e só depois decidir, o algoritmo **já direciona tráfego para a variante que está performando melhor enquanto o teste roda**, reduzindo o custo de "gastar" usuários numa variante perdedora. É a técnica usada, por exemplo, quando uma empresa testa preços ou recomendações em produção.

### Como isso se conecta ao restante do notebook

O roteiro do curso (Parte 4: descrever → visualizar → Parte 5: testar) é exatamente o mesmo raciocínio de "levantar hipótese, testar, decidir" que aparece na Parte 3 (Excel: "será que quem tem salário menor sai mais da empresa?") — só que ali parou na intuição visual da tabela dinâmica, sem o teste estatístico formal. O teste de hipótese é o passo que falta para transformar uma suspeita visual em uma afirmação com nível de confiança conhecido, seja em Excel, Pandas, ou qualquer outra ferramenta da Parte 0.

**Fontes consultadas (GitHub, pesquisadas para esta seção):**
- [tirthajyoti/Stats-Maths-with-Python](https://github.com/tirthajyoti/Stats-Maths-with-Python) — testes paramétricos básicos (t-test, ANOVA, intervalos de confiança)
- [AllenDowney/ThinkStats2](https://github.com/AllenDowney/ThinkStats2) — testes de permutação/reamostragem (framework `HypothesisTest`)
- [lazyprogrammer/machine_learning_examples](https://github.com/lazyprogrammer/machine_learning_examples) (pasta `ab_testing/`) — A/B testing bayesiano e bandits multi-braço (avançado)

