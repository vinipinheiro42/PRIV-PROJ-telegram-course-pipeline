# GRADE UNIFICADA — Excel

> Etapa 1.3 do CONTRATO (`areas.yaml > contrato_unificacao`). Montada em 2026-09-02 **a partir
> das ementas, sem Whisper** — 754 subtópicos dos 3 cursos aproveitados, reconciliados numa
> sequência própria.
>
> **Esta numeração define os MÓDULOS.** Módulo = tópico desta grade, nunca capítulo de um curso
> individual (os 3 têm estruturas diferentes; a grade existe para reconciliá-las). A janela
> deslizante (`7_janela_deslizante`) opera sobre esta numeração.

## Fontes

| Sigla | Curso | Subtópicos | Papel |
|---|---|---|---|
| **I** | Excel Impressionador — Hashtag (`2013082098`) | 458 | espinha dorsal: define a ordem e a profundidade |
| **C** | Curso Completo de Excel (`1914583658`) | 208 | exemplos aplicados: 91 dos 208 são projeto end-to-end |
| **J** | O Curso Completo Microsoft Excel — João Paulo de Lira (`1399686813`) | 88 | estrutura e nivelamento (ementa textual com timestamps + rótulo de nível) |

Descartado: `1936863161` Imersão Excel — Karine Lagos (funil de lançamento, 4 vídeos).

**Notação de cobertura:** `[I·C·J]` = os três cobrem · `[I··]` = só o Impressionador ·
`[·C·]` = só o Curso Completo · `[··J]` = só o João Paulo.
Quando 2+ cursos cobrem o mesmo subtópico, a explicação no `.ipynb` é **uma só** (fundida) e
**todos** os exemplos aplicados são preservados, creditados por curso.

**Legenda de nível** (herdada dos rótulos do João Paulo, que é o único curso nivelado):
🟢 básico · 🟡 intermediário · 🔴 avançado

---

## MÓDULO 1 — Fundamentos e Interface 🟢

| Subtópico | Cobertura |
|---|---|
| 1.1 O que é uma planilha eletrônica / por que aprender Excel | `[·C·J]` |
| 1.2 Nomenclaturas (célula, intervalo, pasta de trabalho, planilha) | `[I··]` |
| 1.3 Interface e Guias da Faixa de Opções | `[I·C·J]` |
| 1.4 Planilhas (abas): criar, mover, copiar, renomear, colorir | `[I·C·J]` |
| 1.5 Trabalhando com múltiplas planilhas | `[·C·]` |
| 1.6 Opções de exibição da planilha (zoom, quebra de página, tela cheia) | `[I··]` |
| 1.7 Alterando o idioma do Excel (impacto nos nomes de função) | `[I··]` |
| 1.8 Inserção e exclusão de dados | `[·C·J]` |
| 1.9 Ocultar e reexibir células, linhas e colunas | `[I·C·]` |
| 1.10 Ajustar / agrupar linhas e colunas | `[I··]` |
| 1.11 Excluir vs. limpar células (a diferença que gera bug) | `[I··]` |

---

## MÓDULO 2 — Formatação 🟢

| Subtópico | Cobertura |
|---|---|
| 2.1 Fonte e preenchimento | `[I·C·J]` |
| 2.2 Alinhamento e bordas | `[I·C·J]` |
| 2.3 Mesclar e centralizar (e por que evitar em base de dados) | `[I··]` |
| 2.4 Quebra de texto automática | `[I··]` |
| 2.5 Formatação estrutural vs. formatação de células | `[··J]` |
| 2.6 Formatação de números (moeda, percentual, data, contábil) | `[I·C·]` |
| 2.7 Formatos para exibição de dados | `[·C·]` |
| 2.8 **Formatação personalizada** (máscaras: CPF, CEP, telefone) | `[I··]` |
| 2.9 Pincel de formatação | `[I··]` |
| 2.10 Comentários e anotações nas células | `[I·C·J]` |
| 2.11 Inserir imagens, formas e hiperlinks | `[·C·]` |
| 2.12 Formatação Condicional — regras de realce | `[I·C·J]` |
| 2.13 Formatação Condicional — primeiros/últimos | `[I··]` |
| 2.14 Formatação Condicional — barras de dados e escalas de cor | `[I··]` |
| 2.15 Formatação Condicional — conjuntos de ícones | `[I··]` |
| 2.16 Formatação Condicional — realçar a linha inteira | `[I··]` |
| 2.17 Formatação Condicional **com fórmulas** | `[I··]` |

---

## MÓDULO 3 — Atalhos e Produtividade 🟢

O Impressionador é o único com capítulo dedicado (12 vídeos). C e J tratam como aula única.

| Subtópico | Cobertura |
|---|---|
| 3.1 Por que usar atalhos / como incorporar o hábito | `[I··]` |
| 3.2 Navegação: `CTRL+SETA`, `CTRL+SHIFT+SETA` | `[I··]` |
| 3.3 `CTRL+T` (tabela estruturada) | `[I··]` |
| 3.4 Seleção: `CTRL+ESPAÇO`, `SHIFT+ESPAÇO` | `[I··]` |
| 3.5 `CTRL+SHIFT+L` (filtro) | `[I··]` |
| 3.6 Navegação entre abas: `CTRL+PGUP/PGDN`, `CTRL+ALT+T` | `[I··]` |
| 3.7 `CTRL+1` (formatar células) | `[I··]` |
| 3.8 Colar especial por atalho: `ALT+C+V+V`, `ALT+C+V+T` | `[I··]` |
| 3.9 O atalho `ALT` (navegação pela faixa de opções) | `[I··]` |
| 3.10 `CTRL+E` (preenchimento relâmpago) | `[I··]` |
| 3.11 Data e hora: `CTRL+;`, `CTRL+SHIFT+;` | `[I··]` |
| 3.12 Teclas de atalho essenciais (visão geral) | `[·C·J]` |

---

## MÓDULO 4 — Fórmulas e Funções Básicas 🟢

| Subtópico | Cobertura |
|---|---|
| 4.1 Anatomia de uma fórmula (`=`, operadores, precedência) | `[I·C·J]` |
| 4.2 Operadores de soma e subtração | `[I·C·J]` |
| 4.3 Operadores de multiplicação e divisão | `[I·C·J]` |
| 4.4 Criando sequências numéricas | `[I··]` |
| 4.5 Autopreenchimento e reconhecimento de padrões | `[·C·J]` |
| 4.6 `SOMA` e `AutoSoma` | `[I·C·J]` |
| 4.7 `MULT` | `[I··]` |
| 4.8 `MÉDIA` | `[I·C·]` |
| 4.9 `ARRED` (e as variantes de arredondamento) | `[I··]` |
| 4.10 `MÁXIMO` e `MÍNIMO` | `[I·C·]` |
| 4.11 `MAIOR` e `MENOR` (n-ésimo valor) | `[I··]` |
| 4.12 `CONT.VALORES` e `CONT.NÚM` | `[I·C·J]` |
| 4.13 `SUBTOTAL` (função) e a ferramenta Subtotal | `[I··J]` |
| 4.14 Fórmulas matemáticas e estatísticas (visão geral) | `[·C·]` |
| 4.15 Opções de cálculo (automático vs. manual) | `[I··]` |
| 4.16 Exercícios de fixação — funções básicas | `[I·C·J]` |

---

## MÓDULO 5 — Referências, Nomes e Auditoria 🟡

Módulo **reorganizado**: os 3 cursos espalham esse conteúdo, e ele é pré-requisito de tudo que
vem depois. Aqui vira bloco próprio.

| Subtópico | Cobertura |
|---|---|
| 5.1 Referência relativa vs. absoluta (trancamento total, `$`) | `[I·C·J]` |
| 5.2 **Trancamento parcial** (`$A1` vs. `A$1`) — o que quebra matriz de cálculo | `[I··]` |
| 5.3 Referência e transposição de fórmulas | `[··J]` |
| 5.4 Colar Especial destrinchado (valores, fórmulas, formatos, transpor) | `[I·C·J]` |
| 5.5 Definição de nomes / intervalos nomeados | `[I··J]` |
| 5.6 Fórmulas 3D (referência entre múltiplas planilhas) | `[I··]` |
| 5.7 Links entre arquivos e planilhas | `[·C·]` |
| 5.8 Auditoria de fórmulas (rastrear precedentes/dependentes, avaliar fórmula) | `[I··]` |
| 5.9 ⚠️ **gap-fill — Tipos de erro do Excel** | `[gap]` |

> **⚠️ gap-fill 5.9 — Tipos de erro do Excel**
> Nenhum dos 3 cursos trata os erros de forma sistemática. O Impressionador ensina `SEERRO`
> (módulo 11) e Auditoria de Fórmulas, mas em nenhum momento se explica o que cada erro
> significa. Para quem depura planilha de terceiro isso é diagnóstico básico, e a sequência
> pula direto de "escrever fórmula" para "esconder o erro com SEERRO" — o que é justamente o
> anti-padrão.
> Cobrir: `#N/D`, `#VALOR!`, `#REF!`, `#DIV/0!`, `#NOME?`, `#NULO!`, `#NÚM!`, `#DERRAMAMENTO!`
> — o que causa cada um e como corrigir a causa em vez de mascarar.
> **origem:** Microsoft Learn — https://support.microsoft.com/office/detect-errors-in-formulas-3a8acca5-1d61-4702-80e0-99a36a2822c1

---

## MÓDULO 6 — Classificar, Filtrar e Localizar 🟢

| Subtópico | Cobertura |
|---|---|
| 6.1 Classificar (crescente/decrescente, múltiplas colunas) | `[I·C·J]` |
| 6.2 Classificação personalizada / avançada (lista customizada) | `[I··J]` |
| 6.3 Lista personalizada | `[I··]` |
| 6.4 Filtro básico | `[I·C·J]` |
| 6.5 Filtro Avançado (critérios em intervalo, extrair para outro local) | `[I·C·J]` |
| 6.6 Localizar e Substituir (incl. curingas) | `[I··J]` |
| 6.7 Segmentação de dados (slicer) | `[I·C·]` |
| 6.8 Análise Rápida | `[I··]` |
| 6.9 Exercícios de fixação | `[I·C·]` |

---

## MÓDULO 7 — Tabelas Estruturadas 🟡

| Subtópico | Cobertura |
|---|---|
| 7.1 O que é tabela estruturada e por que sempre usar | `[I·C·J]` |
| 7.2 Design e nome da tabela | `[I·C·]` |
| 7.3 Referência estruturada: uso da tabela em fórmulas | `[I··]` |
| 7.4 Uso da tabela em validação de dados | `[I··]` |
| 7.5 Tabela + segmentação de dados | `[I·C·]` |
| 7.6 Linha de totais e expansão automática | `[I·C·J]` |

---

## MÓDULO 8 — Limpeza, Preparação e Validação de Dados 🟡

**Módulo crítico e quase exclusivo do Impressionador.** C e J cobrem só validação; nenhum dos
dois ensina Texto para Colunas, Preenchimento Relâmpago ou Remover Duplicadas. Para trilha de
dados, este é o módulo que mais importa antes de SQL.

| Subtópico | Cobertura |
|---|---|
| 8.1 Texto para Colunas — usando delimitadores | `[I··]` |
| 8.2 Texto para Colunas — arrumando bases sujas | `[I··]` |
| 8.3 Texto para Colunas — largura fixa | `[I··]` |
| 8.4 Texto para Colunas — importando arquivos TXT | `[I··]` |
| 8.5 Texto para Colunas — separador decimal (o clássico ponto vs. vírgula) | `[I··]` |
| 8.6 Preenchimento Relâmpago — separar textos | `[I··]` |
| 8.7 Preenchimento Relâmpago — juntar textos | `[I··]` |
| 8.8 Preenchimento Relâmpago — quando usar e quando não confiar | `[I··]` |
| 8.9 Remover Duplicadas — uma única coluna | `[I··]` |
| 8.10 Remover Duplicadas — diversas colunas (chave composta) | `[I··]` |
| 8.11 Consolidar | `[I··]` |
| 8.12 Validação de Dados — criando listas | `[I·C·J]` |
| 8.13 Validação de Dados — mensagens de erro, avisos e informações | `[I··]` |
| 8.14 Validação de Dados — máscara de CPF | `[I··]` |
| 8.15 Validação de Dados — replicando validações | `[I··]` |
| 8.16 Validação de Dados — atualização automática da lista | `[I··]` |
| 8.17 Validação de Dados — intervalos nomeados | `[I··]` |
| 8.18 Validação de Dados — lista condicionada (dependente) | `[I··]` |
| 8.19 Validação de Dados **com fórmulas** | `[I··]` |
| 8.20 Lista de validação usando Caixa de Nome | `[·C·]` |
| 8.21 Exercícios de fixação | `[I··]` |

---

## MÓDULO 9 — Funções Lógicas 🟡

| Subtópico | Cobertura |
|---|---|
| 9.1 `SE` — introdução | `[I·C·J]` |
| 9.2 `SE` — replicar para várias células | `[I··]` |
| 9.3 `SE` composto / `SE` dentro de `SE` | `[I·C·J]` |
| 9.4 `SE` — classificação em faixas | `[I··]` |
| 9.5 `SE` — uso em tabelas | `[I··]` |
| 9.6 `E` — duas e três condições | `[I·C·J]` |
| 9.7 `OU` — duas e três condições | `[I·C·J]` |
| 9.8 `SES` (o substituto moderno do SE aninhado) | `[I··]` |
| 9.9 Exercícios de fixação | `[I·C·J]` |

---

## MÓDULO 10 — Agregação Condicional 🟡

| Subtópico | Cobertura |
|---|---|
| 10.1 `CONT.SE` | `[I·C·J]` |
| 10.2 `CONT.SES` — um critério, dois critérios | `[I·C·J]` |
| 10.3 `SOMASE` | `[·C·J]` |
| 10.4 `SOMASES` — um critério, dois critérios | `[I·C·J]` |
| 10.5 `MÉDIASE` / `MÉDIASES` | `[I·C·J]` |
| 10.6 `MÁXIMOSES` / `MÍNIMOSES` | `[I··]` |
| 10.7 Curinga (`*`, `?`) em `CONT.SES`, `SOMASES` e `PROCV` | `[I··]` |
| 10.8 `SOMARPRODUTO` | `[I·C·]` |
| 10.9 Exercícios combinados `CONT.SES` + `SOMASES` | `[I··]` |

---

## MÓDULO 11 — Busca e Referência 🔴

Maior bloco do Impressionador (parte do cap 09, 78 vídeos). **Complementaridade importante:**
o Impressionador tem `PROCX` e `INDIRETO`; o Curso Completo tem a função legada `PROC`, que o
Impressionador não cobre.

| Subtópico | Cobertura |
|---|---|
| 11.1 `PROCV` — introdução e mecânica | `[I·C·J]` |
| 11.2 `PROCV` — preenchendo bases | `[I··]` |
| 11.3 `PROCV` — uso em tabelas | `[I··]` |
| 11.4 `PROCV` — dados de outras planilhas | `[I··]` |
| 11.5 `PROCV` — valores aproximados | `[I··]` |
| 11.6 `PROCV` — chave composta | `[I··]` |
| 11.7 `PROCV` — com valores repetidos | `[I··]` |
| 11.8 `PROCH` | `[I·C·J]` |
| 11.9 `PROC` (função legada) | `[·C·]` |
| 11.10 Limitações de `PROCV` e `PROCH` | `[I··]` |
| 11.11 `SEERRO` — tratar não-encontrado | `[I··]` |
| 11.12 `SEERRO` — procurar em 2, 3 e mais colunas | `[I··]` |
| 11.13 `PROCX` — introdução | `[I··]` |
| 11.14 `PROCX` — valores não encontrados, aproximados, ordem de pesquisa | `[I··]` |
| 11.15 `CORRESP` — introdução e uso com `PROCV` | `[I·C·]` |
| 11.16 `ÍNDICE` | `[I·C·]` |
| 11.17 `ÍNDICE` + `CORRESP` (a dupla que substitui PROCV) | `[I·C·]` |
| 11.18 `CORRESPX` | `[I··]` |
| 11.19 `DESLOC` — retornar valor, coluna, somatório | `[I·C·]` |
| 11.20 `DESLOC` — uso na validação de dados | `[I··]` |
| 11.21 `INDIRETO` — mecânica | `[I··]` |
| 11.22 `INDIRETO` — uso com `CONT.SES` e outras funções | `[I··]` |
| 11.23 `INDIRETO` — intervalos nomeados | `[I··]` |
| 11.24 Exercícios combinados (`SE` + `PROCV` + `ÍNDICE` + `CORRESP`) | `[I··]` |

---

## MÓDULO 12 — Funções de Texto 🟡

| Subtópico | Cobertura |
|---|---|
| 12.1 Introdução às funções de texto (`ESQUERDA`, `DIREITA`, `EXT.TEXTO`, `NÚM.CARACT`) | `[I·C·J]` |
| 12.2 `CONCAT` / `UNIRTEXTO` / `&` | `[I··]` |
| 12.3 Função `TEXTO` (formatação dentro da fórmula) | `[I··]` |
| 12.4 `ARRUMAR`, `MAIÚSCULA`, `MINÚSCULA`, `PRI.MAIÚSCULA` | `[I·C·J]` |
| 12.5 `LOCALIZAR` / `PROCURAR` / `SUBSTITUIR` | `[I·C·]` |
| 12.6 `TEXTOANTES`, `TEXTODEPOIS`, `DIVIDIRTEXTO` (novas) | `[I··]` |
| 12.7 Aplicação prática — limpeza de base com funções de texto | `[I··]` |
| 12.8 Desafios e exercícios | `[I··]` |

---

## MÓDULO 13 — Funções de Data e Hora 🟡

O Impressionador traz aqui conteúdo **de analytics, não de planilha** (YoY, MoM, acumulado) —
é o subtópico que mais aproveita para o perfil dele.

| Subtópico | Cobertura |
|---|---|
| 13.1 Como o Excel armazena data e hora (número serial) | `[I·C·J]` |
| 13.2 `HOJE`, `AGORA`, `DIA`, `MÊS`, `ANO` | `[I·C·J]` |
| 13.3 `DATADIF` — diferença entre datas | `[I··]` |
| 13.4 Calculando dias úteis (`DIATRABALHOTOTAL`, `DIATRABALHO`) | `[I··]` |
| 13.5 Trabalhando com horas (formato, soma acima de 24h) | `[I·C·]` |
| 13.6 **Crescimento anual (YoY)** | `[I··]` |
| 13.7 **Crescimento anual e mensal (YoY e MoM)** | `[I··]` |
| 13.8 **Análise do valor acumulado** | `[I··]` |
| 13.9 Exercícios de fixação | `[I·C·]` |

---

## MÓDULO 14 — Funções Financeiras 🟡

Praticamente exclusivo do Impressionador (16 vídeos). O Curso Completo cobre só `PGTO`/`VP`/`VF`.

| Subtópico | Cobertura |
|---|---|
| 14.1 Cálculos com porcentagem | `[I··]` |
| 14.2 Juro simples vs. juro composto | `[I··]` |
| 14.3 `VF` (valor futuro) | `[I·C·]` |
| 14.4 `VP` (valor presente) e `NPER` | `[I·C·]` |
| 14.5 `TAXA` | `[I··]` |
| 14.6 Conversão de taxa | `[I··]` |
| 14.7 Fluxo de rendimento | `[I··]` |
| 14.8 `PGTO` | `[I·C·]` |
| 14.9 Conceito de VPL e função `VPL` | `[I··]` |
| 14.10 Conceito e função `TIR` | `[I··]` |
| 14.11 Conceito e cálculo de payback | `[I··]` |
| 14.12 Exercícios de fixação | `[I··]` |

---

## MÓDULO 15 — Tabela Dinâmica 🟡

| Subtópico | Cobertura |
|---|---|
| 15.1 O que é e quando usar tabela dinâmica | `[I·C·J]` |
| 15.2 Como montar (campos, linhas, colunas, valores, filtros) | `[I·C·J]` |
| 15.3 Configurando valores e resumos | `[I·C·]` |
| 15.4 Trabalhando com datas / agrupamento | `[I·C·J]` |
| 15.5 Segmentação de dados na tabela dinâmica | `[I·C·]` |
| 15.6 Conectar segmentações a múltiplas tabelas | `[I··]` |
| 15.7 Linha do Tempo (timeline) | `[I··]` |
| 15.8 Recursos da guia Design | `[I··]` |
| 15.9 Células vazias e tratamento de erro | `[I··]` |
| 15.10 Fonte de dados: alterar e atualizar | `[I··]` |
| 15.11 Campo calculado | `[I·C·]` |
| 15.12 "Mostrar Valores Como" (% do total, acumulado, ranking) | `[I··]` |
| 15.13 Ordenar, mover e mostrar detalhe | `[I··]` |
| 15.14 Gráfico dinâmico | `[I·C·J]` |
| 15.15 Exercícios de fixação | `[I·C·]` |

---

## MÓDULO 16 — Gráficos 🟡

Maior capítulo de gráficos do lote (Impressionador, 49 vídeos, 30+ tipos). **O Curso Completo
tem minigráficos (sparklines), que o Impressionador não cobre.**

| Subtópico | Cobertura |
|---|---|
| 16.1 Como criar um gráfico | `[I·C·J]` |
| 16.2 Opções de formatação de gráfico | `[I·C·J]` |
| 16.3 Escolhendo o tipo certo para o dado | `[I·C·]` |
| 16.4 Colunas e barras (agrupadas, empilhadas) | `[I·C·]` |
| 16.5 Gráfico combinado (linha + coluna) e eixo secundário | `[I·C·]` |
| 16.6 Pizza, rosca e pizza-de-pizza | `[I·C·]` |
| 16.7 **Minigráficos / sparklines** | `[·C·]` |
| 16.8 Dispersão e bolha | `[I··]` |
| 16.9 Linha de tendência e previsão | `[I··]` |
| 16.10 Formatação condicional de gráfico | `[I··]` |
| 16.11 Exibir informações ocultas no gráfico | `[I··]` |
| 16.12 Gráficos de gestão: velocímetro, acompanhamento de meta, Gantt | `[I··]` |
| 16.13 Gráficos de análise: Pareto, Curva ABC, cascata, funil, radar | `[I··]` |
| 16.14 Mapa, mapa 3D, mapa de árvore, explosão solar | `[I··]` |
| 16.15 Bolsa de valores | `[I··]` |
| 16.16 Curva S e círculo de progresso | `[I··]` |
| 16.17 Design: linhas profissionais, colunas arredondadas, variação de cor | `[I··]` |
| 16.18 Preenchimento com imagem / logos de empresas | `[I··]` |
| 16.19 Gráfico de controle (mínimos e máximos) | `[I··]` |
| 16.20 Gráfico do Excel no PowerPoint | `[I··]` |
| 16.21 Dicas de design | `[I··]` |
| 16.22 Exercícios de fixação (8 partes) | `[I·C·]` |

---

## MÓDULO 17 — Matrizes: do CSE aos Dynamic Arrays 🔴

**Complementaridade mais valiosa da grade.** O Curso Completo ensina matriz do jeito legado
(`CTRL+SHIFT+ENTER`); o Impressionador ensina dynamic arrays modernos. Fundir os dois é o que
explica **por que** os dynamic arrays existem — nenhum curso isolado dá essa perspectiva.

| Subtópico | Cobertura |
|---|---|
| 17.1 Conceito de matriz e a fórmula CSE (`CTRL+SHIFT+ENTER`) — o jeito legado | `[·C·J]` |
| 17.2 Matriz em fórmulas | `[·C·J]` |
| 17.3 Matriz em funções | `[·C·]` |
| 17.4 A virada dos dynamic arrays (derramamento / spill) | `[I··]` |
| 17.5 `ÚNICO` | `[I··]` |
| 17.6 `CLASSIFICAR` | `[I··]` |
| 17.7 `FILTRO` | `[I··]` |
| 17.8 `SEQUÊNCIA` | `[I··]` |
| 17.9 `LET` (variáveis dentro da fórmula) | `[I··]` |
| 17.10 `LAMBDA` (função definida pelo usuário, sem VBA) | `[I··]` |
| 17.11 `PEGAR` e `DESCARTAR` | `[I··]` |
| 17.12 `EMPILHARV` e `EMPILHARH` | `[I··]` |
| 17.13 `QUEBRARCOLS` e `QUEBRARLINS` | `[I··]` |
| 17.14 `PARACOL` e `PARALIN` | `[I··]` |
| 17.15 `AGREGAR` | `[I··]` |
| 17.16 `TENDÊNCIA` | `[I··]` |
| 17.17 `PARÂMETRO` e `IMAGEM` | `[I··]` |
| 17.18 `HISTÓRICODEAÇÕES` | `[I··]` |

---

## MÓDULO 18 — Análise e Otimização 🔴

Os 3 cursos cobrem os 4 temas — caso perfeito de fusão com 3 exemplos aplicados distintos.

| Subtópico | Cobertura |
|---|---|
| 18.1 Gerenciador de Cenários | `[I·C·]` |
| 18.2 Atingir Meta | `[I·C·J]` |
| 18.3 Tabela de Dados (análise de sensibilidade) | `[I·C·J]` |
| 18.4 Ativando o suplemento Solver | `[I·C·]` |
| 18.5 O que é Solver e quando usar | `[I·C·J]` |
| 18.6 Solver — modelagem de restrições e otimização | `[I·C·J]` |
| 18.7 Planilha de Previsão (forecast sheet) | `[I··]` |
| 18.8 Exercícios de fixação | `[I·C·]` |

---

## MÓDULO 19 — Proteção e Impressão 🟡

| Subtópico | Cobertura |
|---|---|
| 19.1 Proteger planilha (células bloqueadas vs. liberadas) | `[I·C·J]` |
| 19.2 Proteger pasta de trabalho | `[I··]` |
| 19.3 Protegendo o dashboard | `[I··]` |
| 19.4 Configuração de impressão (área, orientação, escala) | `[I·C·J]` |
| 19.5 Fixar cabeçalho nas páginas de impressão | `[I··]` |
| 19.6 Congelar painéis | `[I·C·J]` |
| 19.7 Separar planilha em várias folhas | `[I··]` |
| 19.8 Exercícios de fixação | `[I··]` |

---

## MÓDULO 20 — Dashboards 🔴

O Impressionador tem 41 vídeos, dos quais 8 são dashboards completos em live. C e J constroem
dashboards **dentro** dos PROJETOS (módulos P1–P6) — daí a cobertura cruzada.

| Subtópico | Cobertura |
|---|---|
| 20.1 O que é um dashboard e o que ele não é | `[I··]` |
| 20.2 Layout geral e modo tela inteira | `[I·C·]` |
| 20.3 Formas: formatar, agrupar, alinhar | `[I··]` |
| 20.4 Planos de fundo com imagens | `[I··]` |
| 20.5 Ícones do Excel e ícones da web | `[I··]` |
| 20.6 Caixas de texto | `[I··]` |
| 20.7 Remover fundo de imagem e corte circular | `[I··]` |
| 20.8 Imagens dinâmicas (uma e várias) | `[I··]` |
| 20.9 Hiperlink como navegação | `[I·C·]` |
| 20.10 Controle: caixa de combinação | `[I·C·]` |
| 20.11 Controle: caixa de listagem | `[I··]` |
| 20.12 Controle: botão de rotação | `[I··]` |
| 20.13 Controle: barra de rolagem | `[I··]` |
| 20.14 Controle: caixa de seleção e botão de opção | `[I··]` |
| 20.15 Indicadores-chave de desempenho (KPI) | `[·C·]` |
| 20.16 Como incrementar o design | `[I··]` |
| 20.17 Dashboards completos — 8 lives guiadas | `[I··]` |

---

## MÓDULO 21 — Macros e Automação 🔴

| Subtópico | Cobertura |
|---|---|
| 21.1 Para que serve uma macro / ativando a guia Desenvolvedor | `[I·C·J]` |
| 21.2 Gravação de macro — introdução | `[I·C·J]` |
| 21.3 Referência absoluta vs. relativa em macro | `[I·C·J]` |
| 21.4 Salvando como `.xlsm` (adaptação da pasta de trabalho) | `[·C·]` |
| 21.5 Botões para acionar macro | `[I··J]` |
| 21.6 Macro para inserir e excluir linhas | `[I··]` |
| 21.7 Macro para atualizar tabela dinâmica | `[I··]` |
| 21.8 Macro de modo tela cheia (ativar/desativar) | `[I··]` |
| 21.9 Ativar macro ao abrir o arquivo | `[I··]` |
| 21.10 Replicando fichas cadastrais | `[I··]` |
| 21.11 Transferindo linhas entre planilhas | `[I··]` |
| 21.12 Macro de preenchimento automático | `[··J]` |
| 21.13 Exercícios de fixação | `[I··]` |
| 21.14 ⚠️ **gap-fill — VBA além da gravação** | `[gap]` |

> **⚠️ gap-fill 21.14 — VBA além da gravação de macro**
> **Os 3 cursos ensinam apenas GRAVAR macro.** Nenhum abre o editor VBA para escrever código: não
> há variável, laço, `Sub`/`Function`, `If`, tratamento de erro ou objeto (`Range`, `Worksheet`).
> O João Paulo é explícito no título — "Para que servem e como fazer (Sem precisar programar)".
> A sequência salta de "gravar cliques" direto para nada, e macro gravada não resolve nada que
> dependa de condição ou repetição.
> Cobrir o mínimo: editor VBE, `Sub`, variáveis e tipos, `Range`/`Cells`, `For Each`, `If`,
> `On Error`, e como ler/editar o código que a gravação gerou.
> **origem:** Microsoft Learn — https://learn.microsoft.com/office/vba/api/overview/excel
>
> Nota de escopo: para o objetivo de dados, **Power Query (módulo 22) resolve mais que VBA**.
> Este gap-fill é o mínimo para o Luiz conseguir ler e ajustar macro de terceiro, não uma
> trilha de VBA. Se ele preferir, pode ficar como módulo opcional no fim.

---

## MÓDULO 22 — Power Query: ETL no Excel 🔴

Exclusivo do Impressionador (21 vídeos). Incluído por decisão D-E1 — não é BI produtizado, é o
motor de ETL nativo do Excel. **É a ponte conceitual para SQL**, que é o próximo da sequência
do canal.

| Subtópico | Cobertura |
|---|---|
| 22.1 O que é e como obter o Power Query | `[I··]` |
| 22.2 Guia Página Inicial | `[I··]` |
| 22.3 Guias Transformar e Adicionar Coluna | `[I··]` |
| 22.4 Remover linhas vazias e promover cabeçalhos | `[I··]` |
| 22.5 Editar consulta (e a natureza de passos encadeados) | `[I··]` |
| 22.6 Dividir colunas e substituir valores | `[I··]` |
| 22.7 Colunas de exemplos | `[I··]` |
| 22.8 Arredondamento e coluna condicional | `[I··]` |
| 22.9 Mesclar consultas (= JOIN) | `[I··]` |
| 22.10 Separar bases | `[I··]` |
| 22.11 Trabalhando com datas no Power Query | `[I··]` |
| 22.12 Transformar colunas em linhas (unpivot) | `[I··]` |
| 22.13 Colunas dinâmicas (pivot) | `[I··]` |
| 22.14 Filtrar linhas e preencher para baixo | `[I··]` |
| 22.15 Compilar planilhas (append) | `[I··]` |
| 22.16 Compilar pastas de trabalho (pasta inteira) | `[I··]` |
| 22.17 Importando o resumo de uma base | `[I··]` |
| 22.18 Correção de erros no Power Query | `[I··]` |
| 22.19 Exercícios de fixação | `[I··]` |

---

## MÓDULO 23 — Power Pivot: Modelagem Dimensional e DAX 🔴

Exclusivo do Impressionador (16 vídeos). Incluído por decisão D-E2 — **bate direto no
"separar dimensões e fatos" do feedback do Guilherme.**

| Subtópico | Cobertura |
|---|---|
| 23.1 Conhecendo o Power Pivot | `[I··]` |
| 23.2 Diferenças entre Power Pivot e Power Query | `[I··]` |
| 23.3 **Tabelas fato x tabelas dimensão** | `[I··]` |
| 23.4 Relacionamentos no Power Pivot | `[I··]` |
| 23.5 Medidas e KPIs | `[I··]` |
| 23.6 Criar medida vs. adicionar coluna calculada | `[I··]` |
| 23.7 DAX de agregação: `SUM`, `COUNT`, `AVERAGE` | `[I··]` |
| 23.8 DAX de contagem: `COUNTA`, `DISTINCTCOUNT` | `[I··]` |
| 23.9 DAX lógico: `IF`, `AND`, `OR`, `IFERROR` | `[I··]` |
| 23.10 `CALCULATE` — o conceito central de contexto de filtro | `[I··]` |
| 23.11 `CALCULATE` com vários filtros | `[I··]` |
| 23.12 `ALL` (remover contexto) | `[I··]` |
| 23.13 `RELATED` e uso com outras funções | `[I··]` |
| 23.14 Iteradores: `SUMX`, `AVERAGEX`, `MAXX`, `MINX` | `[I··]` |
| 23.15 Inteligência temporal: `DATEADD`, `DATESYTD` | `[I··]` |

---

## MÓDULO 24 — IA no Excel 🟡

Exclusivo do Impressionador (12 vídeos). Incluído por decisão D-E6 — diferencial de conteúdo
para o canal em 2026.

| Subtópico | Cobertura |
|---|---|
| 24.1 O que é inteligência artificial (nivelamento) | `[I··]` |
| 24.2 Aplicações de IA em planilha | `[I··]` |
| 24.3 O ChatGPT como apoio ao Excel | `[I··]` |
| 24.4 Suplemento "ChatGPT for Excel" | `[I··]` |
| 24.5 `AI.ASK` | `[I··]` |
| 24.6 `AI.LIST` | `[I··]` |
| 24.7 Cuidados ao usar `AI.ASK` e `AI.LIST` | `[I··]` |
| 24.8 `AI.FILL` | `[I··]` |
| 24.9 `AI.FORMAT` | `[I··]` |
| 24.10 `AI.EXTRACT` | `[I··]` |
| 24.11 `AI.TRANSLATE` e o erro "Too Many Requests" | `[I··]` |
| 24.12 Microsoft Copilot no Excel | `[I··]` |

---

## MÓDULO 25 — Google Sheets 🟡

Exclusivo do Impressionador (17 vídeos). Incluído por decisão D-E3 (o Luiz decidiu incluir; a
recomendação original era excluir). **Posicionado no fim de propósito** — é outra ferramenta, e
misturar antes poluiria a sequência de Excel.

| Subtópico | Cobertura |
|---|---|
| 25.1 Apresentando o Google Sheets | `[I··]` |
| 25.2 Compartilhar e exportar | `[I··]` |
| 25.3 Formatação condicional no Sheets | `[I··]` |
| 25.4 Tabela dinâmica no Sheets | `[I··]` |
| 25.5 Funções no Sheets (o que muda) | `[I··]` |
| 25.6 Dashboard no Sheets | `[I··]` |
| 25.7 Imagens dinâmicas no Sheets | `[I··]` |
| 25.8 Formulário (Google Forms → Sheets) | `[I··]` |
| 25.9 QR Code no Sheets | `[I··]` |
| 25.10 Consolidar tabelas e arquivos | `[I··]` |
| 25.11 Importação de dados (`IMPORTRANGE`, `IMPORTHTML`) | `[I··]` |
| 25.12 Hiperlink e truques | `[I··]` |
| 25.13 **Excel vs. Google Sheets** — quando usar cada um | `[I··]` |
| 25.14 Trazer dados do Google Planilhas para o Excel | `[I··]` |

---

# PROJETOS APLICADOS (transversais)

Não são módulos da sequência — são **os exemplos aplicados** que atravessam vários módulos.
Entram no `.ipynb` como projeto guiado ao fim dos módulos que exercitam.

| # | Projeto | Fonte | Vídeos | Módulos que exercita |
|---|---|---|---|---|
| P1 | Recibo de Pagamento Autônomo | `C` cap 03 | 10 | 1, 2, 4 |
| P2 | Controle de Estoque Simplificado | `C` cap 09 | 10 | 8, 9, 10, 16 |
| P3 | **Projeto 8020** (planilha de gestão completa) | `J` cap 13 | 22 sub-aulas | 4, 9, 10, 11, 16, 21 |
| P4 | **Projeto Final — Fluxo de Caixa** | `C` cap 14 | 35 | 5, 7, 8, 11, 13, 16, 20 |
| P5 | Perfil do Cliente (com score de cliente) | `C` cap 16 | 18 | 10, 11, 13, 15, 20 |
| P6 | Gestão de Investimentos (ações e FIIs) | `C` cap 17 | 18 | 13, 14, 16, 20 |
| P7 | 8 Dashboards guiados em live | `I` cap 18 | 21 | 20 |

**P4 e P5 são os mais valiosos para o perfil dele:** P4 tem modelagem de plano de contas em 2
níveis, regime de caixa vs. competência e consolidação — é modelagem dimensional na prática,
antes de existir a palavra. P5 tem cálculo de score de cliente, que é feature engineering em
planilha.

---

# Resumo da grade

| | |
|---|---|
| Módulos | **25** + 7 PROJETOS transversais |
| Subtópicos | **~300** (consolidados de 754 dos 3 cursos) |
| Subtópicos cobertos por 2+ cursos | ~90 → explicação fundida, exemplos de todos preservados |
| Subtópicos exclusivos do Impressionador | ~180 |
| Subtópicos exclusivos do Curso Completo | ~12 (destaque: minigráficos, `PROC`, matriz CSE) |
| Subtópicos exclusivos do João Paulo | ~5 |
| ⚠️ gap-fill identificados | **2** (5.9 tipos de erro · 21.14 VBA) |
| Vídeos a transcrever | **682** (458 I + 208 C + 16 J) |

## Gaps pedagógicos encontrados (etapa 4.5, passo 4)

Revisei a sequência procurando salto do tipo que você descreveu (TIPAGEM → REPETIÇÃO →
PARALELISMO sem o meio). Encontrei **2 saltos reais** e ambos já estão inseridos na grade
marcados:

1. **5.9 — Tipos de erro do Excel.** A sequência ia de "escrever fórmula" direto para "esconder
   o erro com `SEERRO`" (módulo 11), sem nunca dizer o que cada erro significa. Isso ensina o
   anti-padrão: mascarar em vez de corrigir a causa.
2. **21.14 — VBA além da gravação.** Os 3 cursos param na macro gravada. Salto de "gravar
   cliques" para nada — e macro gravada não resolve condição nem repetição.

**Dois quase-gaps que decidi NÃO marcar** (cobertura existe, ainda que espalhada), para não
inflar gap-fill sem necessidade:
- *Importação de CSV/TXT e encoding*: coberto em 8.4/8.5 (Texto para Colunas) e no módulo 22.
- *Intervalos nomeados*: existia espalhado em 3 lugares; resolvido reorganizando como 5.5, sem
  precisar escrever conteúdo novo.

## Próximo passo

Etapa 1.4 — transcrever. Pela janela deslizante, o bootstrap é **módulos 1, 2 e 3**:

| Módulo | Vídeos a transcrever | Fontes |
|---|---|---|
| 1 — Fundamentos e Interface | ~28 | I cap 03 (5) · C cap 02 (17) · J block 2 (1 vídeo, 9 sub-aulas) |
| 2 — Formatação | ~42 | I cap 05 (24) · C cap 04 (15) · J block 3 (1 vídeo) |
| 3 — Atalhos e Produtividade | ~14 | I cap 04 (12) · C/J (aulas pontuais) |

**~84 vídeos ≈ 7h de Whisper** para o bootstrap dos 3 primeiros módulos — cabe em um run
noturno, e é bem menor que os 682 do total.
