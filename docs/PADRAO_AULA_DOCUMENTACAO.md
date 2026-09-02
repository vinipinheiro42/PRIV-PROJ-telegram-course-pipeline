# Padrão "Aula-Documentação" — formato obrigatório de conteúdo nos notebooks finais

Definido em 2026-08-28, a partir da correção de um gap pedagógico real encontrado na Seção 11
do notebook de Linguagens (SQL): o texto pulava de fundamentos direto pra `GROUP BY`, sem
nunca ensinar `SELECT` básico, `WHERE`, `ORDER BY` ou `LIMIT`. A causa raiz era o formato —
texto corrido sintetizado a partir das transcrições, sem uma estrutura pedagógica que
obrigasse cobrir pré-requisitos em ordem. Este documento fixa o formato que resolve isso, e
que passa a ser **obrigatório** para todo tópico de todo notebook gerado por este pipeline
daqui pra frente (ver `WORKFLOW_UNIFICACAO.md`, etapa de síntese, e
`io_schemas/telegram_transcricao_unificacao.yaml`).

## Por que um formato fixo, e não só "texto bem escrito"

Uma síntese em texto corrido — mesmo bem deduplicada, mesmo bem escrita — não garante duas
coisas que este formato garante estruturalmente:

1. **Ordem pedagógica correta.** Um índice numerado (`##.1`, `##.2`, ...) força quem escreve a
   decidir explicitamente a sequência de pré-requisitos antes de escrever qualquer exemplo —
   é impossível "esquecer" de ensinar `SELECT *` antes de `GROUP BY` se o índice já reserva um
   número pra isso.
2. **Profundidade mínima garantida por conceito.** Exigir 15 exemplos (5 básico/5
   intermediário/5 avançado) por subtópico impede o problema oposto — um conceito citado en
   passant, sem prática suficiente pra realmente fixar.

## O template completo

```
AULA ## - [NOME DO TÓPICO]

##.1 TÓPICO PRINCIPAL
  ##.1.1 Subtópico 1
  ##.1.2 Subtópico 2
  ##.1.N Subtópico N

##.2 SEGUNDO TÓPICO
  ##.2.1 ...
  (mesma estrutura)

##.3 TERCEIRO TÓPICO
  (mesma estrutura)

##.N TÓPICO FINAL
  (mesma estrutura)

##.(N+1) MINI PROJETO COMPLETO
  — usa TODOS os tópicos acima, em sequência progressiva, sobre um dataset/ferramenta real

##.(N+2) FLUXOGRAMA + MAPA MENTAL
  — diagrama Mermaid mostrando a progressão do conteúdo e onde ele se encaixa no roadmap
    geral da subárea
```

`##` é o número da aula/seção dentro do notebook (ex: Seção 11 → `AULA 11`). A numeração de
subtópico (`##.1.1`, `##.1.2`...) é sequencial dentro de cada tópico principal, reiniciando a
cada tópico novo (`##.2.1` começa de novo em 1, não continua a contagem do tópico anterior).

## Estrutura obrigatória de cada subtópico

Todo subtópico (`##.N.M`) precisa conter, nesta ordem, os 5 blocos abaixo — nenhum é opcional:

### 1. `[CONTEÚDO TEÓRICO]`
Explicação teórica completa e tecnicamente precisa do conceito, **com a fonte citada
explicitamente**. Fonte válida é uma destas duas:
- **Documentação oficial ou livro-texto reconhecido** da tecnologia em questão (ex: para SQL,
  a documentação do PostgreSQL em [postgresql.org/docs](https://www.postgresql.org/docs/) e o
  padrão SQL ANSI que ela segue de perto; para Python/Pandas, a documentação oficial em
  [pandas.pydata.org/docs](https://pandas.pydata.org/docs/); para Excel, a documentação da
  Microsoft). Nunca uma fonte de segunda mão sem checar (blog não-oficial, resumo de terceiro).
- **Um dos cursos já sintetizados na mesma síntese** — cite qual (ex: "conforme visto no curso
  X, seção Y desta síntese").

Nunca inventar uma explicação sem base — se não houver fonte confiável disponível para
verificar um detalhe técnico, é preferível registrar a incerteza do que apresentar como fato.

### 2. `[ANALOGIA]`
Uma analogia concreta, do cotidiano, que torna o conceito abstrato intuitivo sem sacrificar
precisão técnica na explicação teórica que já veio antes. A analogia complementa a teoria, não
a substitui — nunca é a única explicação do conceito.

### 3. 5 exemplos básicos
Código real (não pseudocódigo) + uma frase de explicação por exemplo. Nível: primeiro contato
com o conceito, sem combinar com outros tópicos ainda não vistos na aula.

### 4. 5 exemplos intermediários
Código real + explicação. Nível: já combina o conceito atual com conceitos de subtópicos
anteriores da mesma aula (não de aulas futuras) — mostra o conceito em uso realista, não
isolado.

### 5. 5 exemplos avançados
Código real + explicação. Nível: usa recursos avançados da tecnologia (funções de janela,
subqueries, extensões específicas do SGBD/biblioteca, etc.) — o teto do que um praticante
avançado faria com aquele conceito especificamente.

## Público-alvo: da pré-adolescência ao avançado, na mesma aula

O texto precisa ser compreensível por alguém sem nenhum conhecimento prévio de dados — a
teoria e a analogia carregam esse peso — mas os exemplos avançados de cada subtópico precisam
chegar ao nível de um praticante experiente. Não existe "versão fácil" e "versão difícil"
separadas: é a mesma aula, com uma rampa de dificuldade explícita (básico → intermediário →
avançado) dentro de cada subtópico.

## Estilo de escrita: raciocínio passo a passo (chain-of-thought)

Ao escrever o `[CONTEÚDO TEÓRICO]`, não pular direto pra conclusão — mostrar o raciocínio que
leva até ela. Por exemplo, não escrever só "GROUP BY exige que colunas fora de agregação
apareçam no agrupamento"; explicar *por que* isso é uma regra (o banco não sabe qual das
várias linhas do grupo mostrar pra aquela coluna, então recusa a consulta) antes de enunciar a
regra. Isso vale também pra escolha dos exemplos — a progressão básico→intermediário→avançado
deve ser incremental de fato (cada exemplo intermediário adiciona uma variável nova em cima do
que já foi visto no básico), não uma lista arbitrária de 15 usos desconectados.

## Mini projeto: dataset real, não inventado

Todo mini projeto usa um dataset ou ferramenta **real, público, com link verificável** —
Kaggle, UCI Machine Learning Repository, GitHub, documentação oficial de uma ferramenta. Nunca
um dataset genérico inventado ("imagine uma tabela de vendas"). O mini projeto percorre os
tópicos principais da aula em ordem progressiva (não pula etapas), mostrando o mesmo dataset
sendo trabalhado do início ao fim — não são exemplos soltos re-embalados como "projeto".

## Fluxograma + mapa mental: Mermaid, sempre dois blocos

A seção final de cada aula tem sempre dois elementos:
1. **Fluxograma Mermaid** (```mermaid flowchart TD```) — mostra a estrutura interna da própria
   aula (tópicos → subtópicos → mini projeto) e sua ligação com a aula/seção seguinte do mesmo
   notebook.
2. **Mapa mental em texto estruturado** — mostra onde esta aula se encaixa no roadmap
   *completo* da subárea (todas as seções do notebook, não só as adjacentes), com uma marcação
   explícita tipo `[VOCÊ ESTÁ AQUI]`.

## Formato do arquivo final

O notebook `.ipynb` gerado a partir da síntese precisa:
- Ser um `.ipynb` válido (JSON no formato nbformat), executável/legível no VS Code.
- Ter cada bloco de código em uma célula distinta, com comentário explícito se o notebook não
  tem runtime pra rodar aquela linguagem de fato (ex: SQL num notebook Python/Markdown) —
  deixar claro que é "exemplo de sintaxe para leitura", não código executável ali.
- Seguir a mesma separação de células markdown (teoria/analogia/texto) vs. blocos de código já
  usada nos notebooks existentes (gerados por `rebuild_area_notebook.py`, que converte cada
  `## `/`### ` do markdown de síntese numa célula).

## Onde este padrão se aplica no pipeline

Este documento é referenciado como parte **obrigatória** da etapa de síntese em
`docs/WORKFLOW_UNIFICACAO.md` e em `io_schemas/telegram_transcricao_unificacao.yaml` — a
partir de 2026-08-28, "gerar o notebook final" não significa mais "sintetizar/deduplicar texto
corrido": significa aplicar esta estrutura de aula-documentação a cada tópico da síntese antes
de rodar `rebuild_area_notebook.py`.

## Dívida técnica retroativa (notebooks já existentes antes deste padrão)

Notebooks gerados antes de 2026-08-28 estão majoritariamente em formato de **texto corrido
sintetizado** (teoria + exemplos soltos), não no formato de aula-documentação completo (índice
numerado, 15 exemplos por subtópico, mini projeto, fluxograma). Não foram reescritos
retroativamente de uma vez — fica registrado aqui como mapa de prioridade para decisão futura:

| Notebook | Status | Observação |
|---|---|---|
| `07_LINGUAGENS/LINGUAGENS_unificado.ipynb`, Seção 11 | ✅ Já no padrão novo | Reescrita completa em 2026-08-28 (motivo da criação deste documento) |
| `07_LINGUAGENS/LINGUAGENS_unificado.ipynb`, Seções 1-10, 12 | ❌ Texto corrido | Fundamentos, modelagem, DDL/DML, setup (1-10) e JOIN/CTE/subqueries (12) — todas em formato de síntese por texto, sem índice numerado nem 15 exemplos por subtópico. Seção 12 é a próxima candidata natural (usa a Seção 11 como pré-requisito direto). |
| `08_CLAUDE/MODULO_01_claude_fundamentos.ipynb` | ❌ Texto corrido | Conteúdo sobre o ecossistema Claude (Chat, Cowork, Code) — nenhum código/exemplo técnico no sentido de linguagem de programação, então o template precisaria de adaptação (não há "5 exemplos de sintaxe" óbvios pra um produto de uso, mais próximo de "5 casos de uso" por subtópico). |
| `08_CLAUDE/MODULO_02_claude_fundamentos.ipynb` | ❌ Texto corrido | Fundamentos/configuração — mesma observação do Módulo 01. |
| `08_CLAUDE/MODULO_03_claude_fundamentos.ipynb` | ❌ Texto corrido | Skills — mesma observação. |
| `06_ANALISE_DADOS/ANALISE_DADOS_unificado.ipynb` | ❌ Texto corrido | Panorama de ferramentas, Matplotlib/Seaborn, Pandas, Excel, teste de hipótese — nenhuma seção usa índice numerado/15 exemplos. Boa candidata a próxima reescrita: já tem código real (Python/Pandas) e trava clara de pré-requisitos (ex: `read_csv` antes de `describe`, `describe` antes de teste de hipótese), então o template se aplica sem adaptação. |

**Recomendação de prioridade (não decidida, para o Luiz escolher depois):** a Seção 12 de
Linguagens (JOIN/CTE/subqueries) é a mais barata de reescrever agora, porque já compartilha
contexto direto com a Seção 11 recém-reescrita. O notebook de Análise de Dados é o segundo
candidato mais natural, por já ter código executável real (Python) sem precisar adaptar o
template para conteúdo não-técnico como os módulos do Claude.
