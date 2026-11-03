# GRADE UNIFICADA — SQL (DRAFT — pendente de revisão do Luiz)

> Etapa 1.3 do CONTRATO (`areas.yaml > contrato_unificacao`). Montada em 2026-09-07 a partir
> das ementas (sem Whisper), após corrigir um bug de scan que truncava o SQL Impressionador
> em 600 mensagens (faltavam os capítulos 1-14, os fundamentos). Ementas regeradas com
> `--limit 1500`: nenhum dos 7 cursos bateu no teto depois disso.

## Fontes

| Sigla | Curso | Canal ID | Vídeos | Papel |
|---|---|---|---|---|
| **I** | SQL Impressionador-Hashtag-2023 | `2144844308` | 828 | espinha dorsal = a trilha **[MySQL] caps. 32-45** (14 capítulos). As trilhas SQL Server/PostgreSQL/Oracle do mesmo curso viram apêndice de sintaxe (módulo 14) |
| **IFPB** | Banco de Dados Relacional SQL-IFPB-2020 | `1871064487` | 129 | teoria formal (MER, álgebra relacional, dependência funcional) que o Impressionador não cobre — universitário, não bootcamp |
| **M** | Master Modern SQL and PostgreSQL (Vibe Coding/AI) | `3612618267` | 32 | PostgreSQL prático + tópicos avançados (window functions, views materializadas, concorrência/ACID) que o track MySQL do Impressionador não alcança + trilha de "vibe coding com Copilot" (fora do escopo SQL puro) |
| **RW** | Real-World SQL Projects - 5 Case Studies | `3545157609` | 30 | 5 estudos de caso aplicados (SQL Server), sem teoria nova — bom para exercícios/projeto |
| **E** | Python and SQL Essentials for Data/AI/ML | `3281734446` | 54 | **só os 17 primeiros vídeos são SQL** (módulo "SQL for Data Engineering"); os outros 37 são Python puro — pertencem à subárea `python`, não `sql` |
| **B** | The Complete SQL and Power BI Bootcamp | `3601747280` | 20 | MySQL básico, curto — bom nivelamento/reforço do módulo 1-4 (mesmo SGBD da espinha dorsal) |
| **GA4** | Query GA4 Data In Google BigQuery | `2773308970` | 96 | **não é um curso de SQL genérico** — é BigQuery aplicado a dados de GA4, com sintaxe e funções (`UNNEST`, tabelas particionadas por data) específicas do BigQuery. Trata-se de um módulo avançado/especializado, não backbone |

**Decisão tomada (2026-09-07, confirmada pelo Luiz): MySQL é a espinha dorsal.** O Impressionador
repete o mesmo conteúdo de SQL 4 vezes (uma trilha completa por SGBD). Em vez de tratar as
4 como módulos paralelos completos (~4x o volume de transcrição/estudo para conteúdo majoritariamente
idêntico), os módulos 1-12 seguem a ordem e a profundidade do track **[MySQL]** (caps. 32-45,
14 capítulos, termina em Subqueries — não chega a Window Functions/Procedures/Triggers dentro
do próprio track MySQL do Impressionador, por isso módulos 7+ puxam de M/IFPB para completar).
As trilhas SQL Server, PostgreSQL e Oracle do mesmo curso viram o **módulo 14 — apêndice de
sintaxe por SGBD**, documentando só o que muda de fato (instalação, funções de data/texto,
peculiaridades), sem repetir a explicação de conceito.

---

> Notação: `I` aqui = especificamente o track **[MySQL]** do Impressionador (caps. 32-37 para
> os módulos 1-3). Onde outro curso cobre o mesmo subtópico só em outro SGBD (ex: SQL Server,
> PostgreSQL), a explicação principal continua vindo do MySQL — o outro SGBD só entra no
> módulo 14 (apêndice de sintaxe) se a sintaxe divergir de forma relevante.

## MÓDULO 1 — Fundamentos: dados, SQL, SGBDs, primeira consulta 🟢

*(Impressionador [MySQL] caps. 32-34: Introdução, Instalação, Consultas Básicas)*

| Subtópico | Cobertura |
|---|---|
| 1.1 O que é um banco de dados / o que é um SGBD | `[I·IFPB···]` |
| 1.2 O que é SQL, o que é uma Query | `[I···B]` |
| 1.3 DDL, DML, DCL, DQL — grupos de comando SQL | `[I·IFPB·M··]` |
| 1.4 "Não confunda os SQLs" — SQL vs MySQL/SQL Server/PostgreSQL/Oracle (alfabeto vs. caderno) | `[I·····]` |
| 1.5 Profissionais de banco de dados (DBA, engenheiro de dados etc.) | `[I·IFPB····]` |
| 1.6 Instalação do MySQL + tour pelo MySQL Workbench | `[I···M··B]` |
| 1.7 Importando o banco de dados de exemplo / definindo banco padrão | `[I······]` |
| 1.8 `SELECT` — sintaxe básica, formas de executar código, cuidado com `;` | `[I····E·]` |
| 1.9 `AS` (renomear colunas/tabelas), `LIMIT`/`OFFSET`, `DISTINCT` | `[I·····B]` |
| 1.10 `ORDER BY` | `[I······]` |

## MÓDULO 2 — Filtros, Operadores e Manipulação Básica 🟢

*(Impressionador [MySQL] cap. 35: Filtros + fundamentos de CRUD antecipados de cap. 43)*

| Subtópico | Cobertura |
|---|---|
| 2.1 `WHERE` | `[I·····E]` |
| 2.2 Operadores lógicos `AND`/`OR`/`NOT` | `[I······]` |
| 2.3 `IS NULL`/`IS NOT NULL` — e por que NULL ≠ vazio | `[I······]` |
| 2.4 `LIKE`, `IN`/`NOT IN`, `BETWEEN` | `[I······]` |
| 2.5 CRUD básico: `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` vs `DROP` | `[I·M··E·]` |
| 2.6 Tipos de dados SQL, `CREATE`/`SHOW`/`DROP TABLE`, Constraints | `[I·IFPB·ME·]` |

## MÓDULO 3 — Operações Básicas, Agregação e Agrupamento 🟢

*(Impressionador [MySQL] caps. 36-37: Operações Básicas/Funções de Agregação, Agrupamentos)*

| Subtópico | Cobertura |
|---|---|
| 3.1 Operações aritméticas e funções de arredondamento | `[I······]` |
| 3.2 Funções de agregação: `COUNT`/`COUNT DISTINCT`, `SUM`, `AVG`, `MIN`, `MAX` | `[I·IFPB··E·]` |
| 3.3 `GROUP BY` | `[I·IFPB·M·E·]` |
| 3.4 `GROUP BY` + `WHERE` | `[I······]` |
| 3.5 `GROUP BY` + `HAVING` | `[I·····E]` |

---

## Esqueleto dos módulos seguintes (nível capítulo — detalhar quando a janela chegar lá)

Esta parte **não está no nível de subtópico ainda** — é o mapa de onde cada curso entra,
suficiente para aprovar a ordem antes de eu detalhar módulo por módulo (mesmo princípio da
janela deslizante: só aprofundo o que vai ser transcrito a seguir).

| Módulo (proposto) | Conteúdo | Cursos que cobrem |
|---|---|---|
| 4 | Funções de texto e data (MySQL: `LENGTH`, `CONCAT`, `LCASE`/`UCASE`, `LEFT`/`RIGHT`, `REPLACE`, `INSTR`/`MID`, `DAY`/`YEAR`/`MONTH`, `NOW`/`CURDATE`, `DATE_DIFF`/`DATE_ADD`/`DATE_SUB`) + Variáveis e `CAST` | I (cap. 38-39) |
| 5 | JOINs (chave primária vs. estrangeira, tabela fato vs. dimensão, INNER/LEFT/RIGHT/FULL/CROSS, UNION) | I (cap. 40), IFPB, M, RW, E |
| 6 | Funções condicionais (`IF`, `IFNULL`/`ISNULL`/`NULLIF`, `CASE-THEN`) | I (cap. 41), E |
| 7 | Views e Views Materializadas | I (cap. 42), M, IFPB, E |
| 8 | Subqueries (escalar, lista, `EXISTS`/`NOT EXISTS`, CTEs) | I (cap. 45), M, IFPB |
| 9 | Window Functions | M, E (o track MySQL do Impressionador não chega aqui — puxar de M/E) |
| 10 | Functions e Stored Procedures | I (cap. 44), M, IFPB |
| 11 | Transactions, Concorrência, ACID | M, IFPB (o track MySQL do Impressionador não cobre — puxar de M/IFPB) |
| 12 | Modelagem: MER, Modelo Relacional, Normalização (1FN/2FN/3FN/BCNF), Álgebra Relacional | IFPB (exclusivo — teoria que o Impressionador não cobre) |
| 13 | Projetos aplicados (estudos de caso end-to-end) | RW (5 estudos de caso), I (PROJETOS 1-3 com Excel/Power BI/Python — trilha SQL Server) |
| 14 (especializado, não backbone) | BigQuery + GA4: schema aninhado, `UNNEST`, tabelas particionadas, funil de eventos | GA4 (96 vídeos — trilha própria, cross-referenciada, não fundida com os módulos 1-13) |
| 15 (apêndice de sintaxe) | Diferenças SQL Server / PostgreSQL / Oracle vs. MySQL (instalação, funções de data/texto próprias, peculiaridades — sem repetir conceito) | I (cap. 2-30 SQL Server, 47-58 PostgreSQL, 60-80 Oracle) |

**Nota sobre o curso "Essentials":** só uso os 17 primeiros vídeos (módulo SQL). Os outros 37
(Python puro) ficam de fora desta grade — pertencem à fila `python`, que ainda não tem ementa
gerada.
