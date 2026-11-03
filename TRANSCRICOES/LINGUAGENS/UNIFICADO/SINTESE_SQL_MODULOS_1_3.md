# LINGUAGENS — SQL: Síntese Unificada (Módulos 1-3)

> Etapa 1.5 do CONTRATO de unificação. Escrito a partir das transcrições reais de
> `TRANSCRICOES/LINGUAGENS/SQL/CURSO_SQL_0{1,2,3,5,6}_*/`, usando `GRADE_sql.md` como
> esqueleto de subtópicos e `MAPA_MODULOS_sql.yaml` como fonte de verdade de qual vídeo
> alimenta qual módulo. Espinha dorsal: track **[MySQL]** do Impressionador (sigla `I`).
> Demais fontes: `IFPB` (teoria formal), `M` (Master Modern SQL/PostgreSQL), `E` (Python and
> SQL Essentials, só os 17 vídeos de SQL), `B` (Bootcamp SQL + Power BI). `RW` (Real-World SQL
> Projects) não entra aqui — é conteúdo do módulo 13 (PROJETOS aplicados).
>
> **Nota sobre SGBDs:** os exemplos de `I` e `B` usam MySQL; os de `M` usam PostgreSQL; os de
> `E` usam PostgreSQL (via Aurora). Onde a sintaxe diverge entre SGBDs (ex: `LIMIT` no MySQL/
> Postgres vs. `TOP` no SQL Server), isso é sinalizado no texto — não é tratado como
> universal.
>
> **Anomalia de dado encontrada:** o vídeo `B/msg0014` ("Filtering with WHERE") tem conteúdo
> **completamente desconexo** do título — é uma aula de Redux Toolkit/React, não de SQL.
> Provável erro de upload/indexação no canal de origem. Não foi usado como fonte para o
> subtópico 2.1; fica registrado aqui como gap de dado, não de conteúdo pedagógico.

---

## MÓDULO 1 — Fundamentos: dados, SQL, SGBDs, primeira consulta 🟢

### 1.1 O que é um banco de dados / o que é um SGBD

> fontes: Impressionador/MySQL (I), IFPB

Um banco de dados é, na explicação mais direta (I), um conjunto de tabelas que se relacionam
entre si — a definição informal parte de um dado isolado (ex: uma compra do João), que sozinho
não é interessante; quando se junta as compras de vários clientes numa estrutura organizada,
tem-se uma **tabela**; e quando várias tabelas relacionadas entre si (vendas, clientes,
produtos) coexistem, tem-se um **banco de dados**. Um banco é composto por **tabelas**,
**campos/atributos** (as colunas) e **registros/tuplas** (as linhas).

O IFPB complementa com uma definição mais formal e por características, útil justamente para
os casos em que a definição de "conjunto de tabelas" é ambígua demais (uma agenda de celular
tecnicamente também seria "dados relacionados"). Um banco de dados, para o IFPB, se define por:
representar um domínio do mundo real (escola, banco, farmácia — o "minimundo" ou "universo de
discurso"); ser uma coleção de dados **logicamente coerente**, não qualquer conjunto solto; ter
**significado inerente** (cada dado representa um fato do minimundo); ser projetado para um
**grupo definido de usuários**; e ter uma **finalidade específica**.

Sobre por que não usar só Excel (I): Excel funciona até um certo volume, mas tem limite de
~1.048.576 linhas por planilha e não oferece o nível de segurança que uma instituição
financeira precisa nem suporta concorrência de milhares de usuários simultâneos — daí a
necessidade de um SGBD de verdade.

**SGBD** (I): sistema de gerenciamento de banco de dados — o programa que permite acessar,
armazenar e manipular os bancos de dados. É composto essencialmente por duas partes: um
**servidor** (onde os dados são fisicamente armazenados) e uma **interface** (onde se escrevem
os comandos SQL). Exemplos: SQL Server, MySQL, PostgreSQL, Oracle Database, MariaDB, SQLite.

O IFPB detalha o que muda de fato quando se adota um SGBD em vez de sistemas de arquivos: toda
a responsabilidade de criar, gerenciar e recuperar arquivos passa a ser do SGBD (é "terceirizar"
o gerenciamento de dados) — o programador só diz *o que* quer (criar tabela, inserir, atualizar)
e o SGBD cuida do *como* fisicamente isso acontece. Um único SGBD gerencia vários bancos de
dados ao mesmo tempo.

### 1.2 O que é SQL, o que é uma Query

> fontes: Impressionador/MySQL (I), Bootcamp (B)

SQL é a linguagem de programação/consulta usada para manipular dados em bancos de dados — a
sigla significa **Structured Query Language** (I) ou, na origem histórica documentada no IFPB
(ver 1.4), *Structured English Query Language* (SEQUEL), depois abreviada para SQL por questões
de marca registrada.

**Query** (I) é simplesmente uma consulta — um pedido de informação feito ao banco de dados.
Toda vez que se lê uma informação do banco (mesmo sem alterar nada), está se fazendo uma query.

O Bootcamp (B) traz uma analogia direta e didaticamente útil: banco de dados é como um armário
digital organizado; SQL é a linguagem que permite "conversar" com esse armário — dizer "me
mostre", "atualize isso" ou "adicione um novo dado". MySQL, por sua vez, **não é a mesma coisa
que SQL** — é o sistema de gerenciamento (o "armário" em si) que entende e executa os comandos
escritos em SQL.

### 1.3 DDL, DML, DCL, DQL — grupos de comando SQL

> fontes: Impressionador/MySQL (I), IFPB, Master Modern SQL (M)

Os quatro grandes grupos de comando SQL, fundindo a explicação de `I` e `M` (equivalentes,
`M` acrescenta exemplos de comando por grupo):

- **DDL** — *Data Definition Language*: cria, altera e exclui tabelas, bancos de dados e outros
  objetos. Comandos: `CREATE`, `ALTER`, `DROP` (I, M).
- **DML** — *Data Manipulation Language*: manipula os dados dentro das tabelas. Comandos:
  `INSERT`, `UPDATE`, `DELETE` (I, M).
- **DQL** — *Data Query Language*: consulta os dados. Comando principal: `SELECT` (I, M). O
  Bootcamp (B) trata DQL como uma categoria própria também, com a mesma definição.
- **DCL** — *Data Control Language*: concede ou retira privilégios de acesso a usuários.
  Comandos: `GRANT`, `REVOKE` (I, M).

O Bootcamp (B) acrescenta um quinto grupo que nem `I` nem `M` mencionam explicitamente como
categoria separada: **TCL** — *Transaction Control Language* — comandos que gerenciam as
mudanças feitas por comandos DML, permitindo salvá-las ou desfazê-las com segurança (`COMMIT`,
`ROLLBACK`). B resume com uma analogia útil: "DDL constrói a casa, DML mobilia, DQL deixa você
olhar dentro, e TCL salva ou desfaz as mudanças."

O IFPB formaliza a mesma divisão em dois grandes blocos dentro do núcleo da linguagem SQL: DDL
(criação/alteração/remoção de tabelas e índices) e DML (inserção, consulta, alteração e exclusão
de tuplas) — e localiza aí também, dentro do núcleo da linguagem, os mecanismos de controle de
restrições de integridade, gatilhos e transações, que serão vistos em módulos futuros.

### 1.4 "Não confunda os SQLs" — SQL vs MySQL/SQL Server/PostgreSQL/Oracle

> fontes: Impressionador/MySQL (I)

Aula exclusiva de `I`, sem equivalente direto nos outros cursos (embora IFPB e B toquem de
raspão no mesmo ponto ao longo de suas próprias explicações — ver 1.1 e 1.2). A confusão mais
comum de quem começa: "eu aprendo SQL ou MySQL? SQL ou SQL Server?" A analogia usada é a do
idioma: o inglês pode ser falado nos EUA, na Inglaterra, no Canadá — é o mesmo idioma, o país
onde ele é usado é irrelevante para o aprendizado da língua em si. Da mesma forma, SQL é a
**linguagem** (o idioma), e MySQL/SQL Server/PostgreSQL/Oracle são os **programas** (os
"países") onde essa linguagem é usada para acessar bancos de dados. Não existem "vários SQLs" —
existe um SQL, e vários programas que o implementam, cada um com pequenas particularidades de
sintaxe.

### 1.5 Profissionais de banco de dados (DBA, engenheiro de dados etc.)

> fontes: Impressionador/MySQL (I), IFPB

O IFPB é a fonte mais completa aqui — distingue dois papéis centrais no desenvolvimento e
operação de um banco de dados:

- **Projetista/administrador de dados**: interage com os usuários/clientes para levantar
  necessidades e entender o domínio (minimundo) a ser representado; define quais dados serão
  armazenados e como serão organizados/estruturados; precisa de forte capacidade de comunicação.
  A analogia usada é a de um **arquiteto**, que projeta a planta de uma casa.
- **DBA — Database Administrator**: implementa o projeto no SGBD (é o "mestre de obras" que
  transforma a planta em casa concreta); depois de implementado, coordena e monitora o
  funcionamento do banco — segurança, controle de acesso, desempenho, backup e replicação
  periódicos. Perfil mais técnico, exige domínio profundo do SGBD escolhido.

O IFPB também descreve os tipos de usuário final: **programadores de aplicações** (desenvolvem
sistemas que interagem com o banco), **usuários especialistas** (acessam via FERRAMENTAS do
SGBD, sem programar) e **usuários paramétricos** (acessam indiretamente, via alguma aplicação —
a maioria dos usuários finais de qualquer sistema).

`I`, no track MySQL, não dedica uma aula própria a esse tópico dentro do recorte dos módulos 1-3
(a introdução do módulo cobre principalmente o roteiro do curso, sem aprofundar em carreiras) —
o conteúdo real vem quase todo do IFPB aqui.

### 1.6 Instalação do MySQL + tour pelo MySQL Workbench

> fontes: Impressionador/MySQL (I), Master Modern SQL (M — instala PostgreSQL/pgAdmin), Bootcamp (B)

O processo de instalação, fundindo os três cursos (cada um instala um SGBD/cliente diferente,
mas a lógica é a mesma): baixar o instalador do site oficial do SGBD, instalar servidor +
ferramenta cliente (MySQL Server + MySQL Workbench em `I`/`B`; PostgreSQL + pgAdmin em `M`),
definir uma senha de administrador (usuário `root` no MySQL, `postgres` no Postgres) durante a
instalação, e depois conectar a ferramenta cliente ao servidor local usando essa senha.

O SGBD é sempre composto por duas partes (reforçando 1.1): o **servidor** (onde os dados moram)
e a **interface** (onde se escreve o código) — no caso do MySQL, respectivamente MySQL Server e
MySQL Workbench.

O tour pelo MySQL Workbench (I) cobre: a barra de menus (File/Edit/View/Query/Database), o botão
de nova janela de consulta (*Query*), a lista de bancos de dados de exemplo já instalados por
padrão (chamados de **esquemas** — no MySQL, "esquema" e "banco de dados" são sinônimos), e a
janela de **Output**, onde aparecem mensagens de sucesso, avisos ou erros de execução. Uma forma
de visualizar uma tabela sem escrever código é clicar nela com o botão direito e escolher
*Select Rows* — o próprio Workbench gera o `SELECT` automaticamente.

O Bootcamp (B) documenta o mesmo processo de instalação do MySQL de forma mais resumida, sem
aprofundar no tour da interface.

### 1.7 Importando o banco de dados de exemplo / definindo banco padrão

> fontes: Impressionador/MySQL (I)

Exclusivo de `I`. Antes de importar as tabelas de exemplo do curso, é preciso criar um banco de
dados vazio (via botão de "novo esquema" no Workbench) com um nome específico combinado com o
material do curso. Depois, usa-se a opção *Server → Data Import*, aponta-se para a pasta com os
arquivos de dados baixados, e marca-se o banco de destino para o Workbench importar as tabelas
automaticamente.

Como um mesmo Workbench pode ter vários bancos de dados abertos (o de exemplo do curso, mais os
bancos padrão do MySQL), é preciso indicar qual deles é o **padrão** para as consultas — feito
clicando com o botão direito no banco desejado e escolhendo *Set as Default Schema* (o nome do
banco fica em negrito quando está marcado como padrão). Sem isso, um `SELECT` de uma tabela sem
qualificar o banco (`SELECT * FROM pedidos`) dá erro, porque o MySQL não sabe em qual banco
procurar a tabela `pedidos` — a alternativa (sem depender do banco padrão) é qualificar o nome
completo: `nome_do_banco.nome_da_tabela` (ex: `base.pedidos`).

### 1.8 `SELECT` — sintaxe básica, formas de executar código, cuidado com `;`

> fontes: Impressionador/MySQL (I), Essentials (E)

A sintaxe mais básica e direta de seleção de todas as colunas de uma tabela (I):

```sql
SELECT * FROM tabela_pedidos;
```

O asterisco (`*`) é um caractere-chave que significa "todas as colunas". O ponto e vírgula
(`;`) marca o fim de um comando — e é aqui que mora um erro clássico de iniciante: **esquecer
o `;` entre dois comandos `SELECT` seguidos faz o MySQL não saber onde um comando termina e o
outro começa**, gerando um erro genérico de sintaxe (`you have an error in your SQL syntax`)
sem indicar a causa real. `I` dedica uma aula inteira só a esse ponto, por ser um erro muito
recorrente mesmo entre programadores mais experientes.

Formas de executar o código no MySQL Workbench (I): clicar no ícone de raio (executa tudo na
janela); selecionar um trecho específico e clicar no mesmo botão (executa só o trecho
selecionado); posicionar o cursor numa linha e usar o segundo ícone de raio (executa só aquela
linha); ou usar atalhos — `Ctrl+Shift+Enter` executa tudo, `Ctrl+Enter` executa só a linha do
cursor.

`E` cobre o mesmo `SELECT` básico de forma mais teórica/conceitual (via PostgreSQL/psql, não
MySQL Workbench): a sintaxe `SELECT coluna FROM tabela` para colunas específicas, ou `SELECT *
FROM tabela` para todas; reforça que **`SELECT` é o comando mais usado no dia a dia de
qualquer analista/cientista de dados** — diferente de `INSERT`, que na prática real é feito
programaticamente (por uma aplicação), não digitado manualmente linha por linha.

### 1.9 `AS` (renomear colunas/tabelas), `LIMIT`/`OFFSET`, `DISTINCT`

> fontes: Impressionador/MySQL (I), Bootcamp (B — só `LIMIT`)

**`AS`** (I): renomeia o nome de exibição de uma coluna no resultado da consulta, sem alterar
o nome real da coluna na tabela — é puramente de visualização. Sintaxe: `SELECT coluna AS
'novo nome' FROM tabela`. Aspas simples são necessárias quando o novo nome é composto (tem
espaço); sem espaço, as aspas são opcionais, mas `I` recomenda usá-las sempre por padronização.
`AS` também pode ser usado para dar um apelido a uma **tabela** (ex: `produtos AS p`), recurso
que se torna mais útil ao estudar `JOIN`s (fora do escopo dos módulos 1-3).

**`LIMIT`/`OFFSET`** (I): `LIMIT n` restringe o resultado às primeiras `n` linhas — útil para
tabelas com muitas linhas, tanto por legibilidade quanto por performance (menos linhas
retornadas = resposta mais rápida). `OFFSET n`, usado em conjunto (`LIMIT 10 OFFSET 5`), pula as
primeiras `n` linhas antes de começar a contar o limite. **Nota de sintaxe entre SGBDs**: no
MySQL/PostgreSQL usa-se `LIMIT`; no SQL Server o comando equivalente é `TOP` — uma das poucas
diferenças reais de sintaxe entre os dois SGBDs mencionada explicitamente por `I`.

`B` documenta `LIMIT` de forma equivalente, mas no contexto mais avançado de paginação: `LIMIT
n OFFSET m` como forma de implementar "páginas" de resultado (útil em aplicações web) — a
mesma mecânica, com o caso de uso adicional de paginação explicitado.

**`DISTINCT`** (I): retorna os valores únicos de uma coluna, eliminando repetições. Sintaxe:
`SELECT DISTINCT coluna FROM tabela`. Útil, por exemplo, para descobrir a lista de marcas
diferentes numa tabela de produtos sem repetição.

### 1.10 `ORDER BY`

> fontes: Impressionador/MySQL (I)

`ORDER BY` ordena o resultado de uma consulta por uma ou mais colunas. Os modificadores `ASC`
(ascendente/crescente — padrão, pode ser omitido) e `DESC` (descendente/decrescente) controlam
a direção: para texto, `ASC` ordena de A a Z; para números, do menor ao maior; para datas, da
mais antiga à mais recente (e o inverso com `DESC`).

Sintaxe: `SELECT * FROM tabela ORDER BY coluna [ASC|DESC]`. É possível ordenar por múltiplas
colunas separando por vírgula — a segunda coluna funciona como critério de desempate quando há
valores repetidos na primeira: `ORDER BY renda_anual DESC, data_nascimento DESC` ordena
primeiro pela renda (do maior para o menor) e, em caso de empate, pela data de nascimento (do
mais novo para o mais velho).

---

## MÓDULO 2 — Filtros, Operadores e Manipulação Básica 🟢

### 2.1 `WHERE`

> fontes: Impressionador/MySQL (I), Essentials (E)

`WHERE` filtra as linhas de uma tabela com base numa condição de comparação entre uma coluna e
um valor. Sintaxe (I): `SELECT colunas FROM tabela WHERE coluna operador valor`. Funciona com
três tipos de coluna, cada um com uma regra própria:

- **Números**: comparação direta, sem aspas — `WHERE renda_anual >= 8000`.
- **Texto**: o valor precisa estar entre aspas simples — `WHERE sexo = 'M'`.
- **Datas**: além de precisarem estar entre aspas simples (como texto), precisam estar no
  **formato americano** (ano-mês-dia) — `WHERE data_nascimento > '2000-01-01'`.

Operadores de comparação disponíveis para todos os três tipos: `=`, `>`, `<`, `>=`, `<=`,
`<>` (diferente).

`E` documenta o mesmo `WHERE` com exemplos equivalentes em PostgreSQL — filtro por string
(`WHERE payment_method = 'Visa'`), por número (`WHERE customer_id = 10000`), por data (`WHERE
order_date = '2024-09-21'`, mesma regra do formato ano-mês-dia) — e acrescenta um detalhe sobre
a ordem de execução que `I` não cobre: o `WHERE` é **aplicado antes de qualquer agregação**
(`SUM`, `COUNT` etc.) — por isso não é possível filtrar por um alias de coluna agregada dentro
do próprio `WHERE` (ver módulo 3, `HAVING`, para o motivo técnico completo).

*(Anomalia de dado: o vídeo do Bootcamp (B) associado a este subtópico pelo título "Filtering
with WHERE" tem conteúdo de outro assunto — Redux Toolkit/React —, não de SQL. Não foi possível
usar B como fonte aqui; ver nota no topo do documento.)*

### 2.2 Operadores lógicos `AND`/`OR`/`NOT`

> fontes: Impressionador/MySQL (I)

Permitem combinar múltiplos filtros na mesma consulta. `AND` exige que **todas** as condições
sejam verdadeiras simultaneamente (`WHERE sexo = 'F' AND escolaridade = 'parcial'` — só retorna
quem satisfaz as duas ao mesmo tempo). `OR` exige que **pelo menos uma** condição seja
verdadeira (`WHERE marca_produto = 'Dell' OR marca_produto = 'Samsung'` — retorna qualquer uma
das duas marcas). `NOT` nega uma condição (`WHERE NOT marca_produto = 'Samsung'`), equivalente
a usar o operador `<>` diretamente (`WHERE marca_produto <> 'Samsung'`) — ambas as formas
funcionam e dão o mesmo resultado.

### 2.3 `IS NULL`/`IS NOT NULL` — e por que NULL ≠ vazio

> fontes: Impressionador/MySQL (I), IFPB

`IS NULL` e `IS NOT NULL` filtram, respectivamente, linhas onde uma coluna está ou não está
com valor nulo. Sintaxe: `WHERE coluna IS NULL` / `WHERE coluna IS NOT NULL` (I). Uso típico:
identificar registros incompletos, como clientes sem telefone cadastrado, para acionar algum
processo de correção.

**Ponto crítico, enfatizado com uma aula própria em `I`**: um valor **nulo (`NULL`) é diferente
de um valor vazio (`''`)**. `NULL` significa "nenhum valor foi informado"; vazio significa que
o campo foi preenchido, mas com uma string sem caracteres — por exemplo, alguém começou a
digitar um telefone, desistiu, e apagou tudo, deixando o campo vazio em vez de nulo. Um filtro
`WHERE telefone IS NULL` **não pega** os valores vazios — para pegar ambos os casos, é preciso
combinar: `WHERE telefone IS NULL OR telefone = ''`.

O IFPB reforça o mesmo ponto do ângulo do que **não** funciona: comparar com `NULL` usando os
operadores normais de igualdade/diferença (`= NULL` ou `<> NULL`) não funciona — o SGBD
simplesmente retorna um resultado vazio, silenciosamente, sem erro. É obrigatório usar `IS
NULL` / `IS NOT NULL`.

### 2.4 `LIKE`, `IN`/`NOT IN`, `BETWEEN`

> fontes: Impressionador/MySQL (I)

**`LIKE`**: filtra linhas onde uma coluna de texto **contém** (não é igual a) um determinado
valor, usando o caractere curinga `%`. Sintaxe: `WHERE coluna LIKE '%valor%'` — o `%` no início
e no fim significa "qualquer texto antes/depois, desde que 'valor' apareça no meio". Sem o `%`,
o comportamento muda: `LIKE 'valor%'` busca textos que **começam** com "valor"; `LIKE
'%valor'` busca textos que **terminam** com "valor" (ex: `WHERE email LIKE '%.br'` encontra
todos os e-mails terminados em `.br`).

**`IN`/`NOT IN`**: alternativa mais legível a uma cadeia de `OR`s repetindo a mesma coluna.
`WHERE marca_produto IN ('Dell', 'Sony', 'Alt')` equivale a `WHERE marca_produto = 'Dell' OR
marca_produto = 'Sony' OR marca_produto = 'Alt'`, mas mais compacto e mais fácil de ler.
`NOT IN` inverte a lógica, trazendo tudo que **não** está na lista.

**`BETWEEN`**: filtra um intervalo (numérico ou de datas), de forma **inclusiva** — os dois
valores-limite entram no resultado. `WHERE preco_unitario BETWEEN 1000 AND 2500`. Para datas,
mantém as mesmas regras de `WHERE` com datas (aspas simples + formato ano-mês-dia):
`WHERE data_nascimento BETWEEN '1995-01-01' AND '1999-12-31'`.

### 2.5 CRUD básico: `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` vs `DROP`

> fontes: Impressionador/MySQL (I), Master Modern SQL (M), Essentials (E)

**CRUD** — sigla que sintetiza os 4 grandes tipos de operação num banco de dados (I, E):
**C**reate (criar), **R**ead (ler), **U**pdate (atualizar), **D**elete (excluir). Em SQL, essas
operações correspondem, respectivamente, a `INSERT`/`CREATE`, `SELECT`, `UPDATE` e `DELETE`.

**`INSERT INTO`** — inserção de dados numa tabela existente (I, M): sintaxe básica
`INSERT INTO tabela (coluna1, coluna2, ...) VALUES (valor1, valor2, ...)`. Múltiplas linhas
podem ser inseridas de uma vez, separando cada conjunto de valores por vírgula: `VALUES (...),
(...), (...)`. A ordem dos valores deve corresponder exatamente à ordem das colunas declaradas
— se a coluna 1 declarada é `id_curso`, o primeiro valor tem que ser um id de curso.

`E` acrescenta um ponto de arquitetura de sistemas real que `I`/`M` não mencionam: na prática
profissional, o comando `INSERT` **manual, digitado linha por linha, é usado quase só em
exemplos didáticos** — em produção, a inserção de grandes volumes de dados é feita
programaticamente (por uma aplicação em Python/Java/etc.) ou via comandos de *load* em massa
(ex: carregar direto de um arquivo CSV/S3), nunca digitando `INSERT` milhões de vezes.

**`UPDATE`** (I, M): atualiza valores já existentes. Sintaxe: `UPDATE tabela SET coluna = novo_valor
WHERE condição`. **O `WHERE` aqui é crítico** — sem ele, a atualização é aplicada a **todas** as
linhas da tabela (comportamento intencional em alguns casos, como reajustar o salário de todos
os empregados em 10% de uma vez — ver módulo 3 do IFPB —, mas um erro grave se a intenção era
atualizar só uma linha específica).

**`DELETE`** (I, M): exclui registros (linhas), não a tabela. Sintaxe: `DELETE FROM tabela
WHERE condição`. Mesma lógica crítica do `UPDATE`: sem `WHERE`, apaga **todas** as linhas da
tabela (a tabela em si permanece, vazia).

**`TRUNCATE TABLE` vs. `DROP TABLE`** (I, M) — a diferença central: `TRUNCATE TABLE` apaga
**todas as linhas** de uma tabela de uma vez, mas a **estrutura da tabela permanece** (colunas,
tipos, tudo intacto — só fica vazia). `DROP TABLE` apaga as linhas **e** a própria tabela — ela
deixa de existir no banco. `E` reforça o motivo prático de se preferir `TRUNCATE` a `DELETE`
sem filtro quando o objetivo é zerar uma tabela grande: `TRUNCATE` é **muito mais rápido**
quando há milhões de linhas, porque não percorre linha a linha como o `DELETE` faz — mas
recomenda sempre consultar o DBA responsável antes de usar `TRUNCATE` em produção.

### 2.6 Tipos de dados SQL, `CREATE`/`SHOW`/`DROP TABLE`, Constraints

> fontes: Impressionador/MySQL (I), IFPB, Master Modern SQL (M), Essentials (E), Bootcamp (B)

**Tipos de dados** — fundindo as explicações de `I`, `IFPB`, `E` e `B` (a lógica é a mesma em
todos; cada um cobre uma fatia diferente da lista):

| Categoria | Tipos | Observação |
|---|---|---|
| Inteiros | `INT`/`INTEGER` (I, IFPB, B); `SMALLINT`, `BIGINT` (IFPB, E) | `SMALLINT` p/ números pequenos (2 bytes), `BIGINT` p/ muito grandes (8 bytes) — E detalha os limites exatos de cada faixa e o custo em bytes de armazenamento |
| Decimais | `DECIMAL(M,D)` (I, IFPB, E, B) | `M` = total de dígitos, `D` = casas decimais — ex: `DECIMAL(10,2)` = até 8 dígitos antes da vírgula + 2 depois |
| Texto fixo | `CHAR(N)` (IFPB, E) | tamanho **fixo** — se o valor for menor que N, o SGBD completa com espaço |
| Texto variável | `VARCHAR(N)` (I, IFPB, E, B) | tamanho **máximo** de N caracteres — o mais usado na prática, porque quase nunca se sabe o tamanho exato de uma string |
| Texto grande | `TEXT`/CLOB (IFPB, E) | sem limite prático — usado para textos muito longos |
| Data | `DATE` (I, IFPB, E, B) | formato ano-mês-dia |
| Data+hora | `DATETIME`/`TIMESTAMP` (IFPB, E) | combina data e hora num único valor |
| Lógico | `BOOLEAN` (IFPB, E) | atenção do IFPB: em SQL, um booleano pode ter **3** valores — verdadeiro, falso **ou desconhecido** (nulo), diferente do booleano de 2 valores das linguagens de programação tradicionais |

**`CREATE TABLE` / `SHOW TABLES` / `DROP TABLE`** (I, B): sintaxe de criação —
`CREATE TABLE nome (coluna1 tipo1, coluna2 tipo2, ...)`. `SHOW TABLES` lista as tabelas do
banco atual; `SHOW DATABASES` lista os bancos existentes (B). `DROP TABLE nome` exclui a
tabela inteira. A cláusula opcional `IF NOT EXISTS` (`CREATE TABLE IF NOT EXISTS ...`) evita um
**erro** duro quando a tabela já existe, transformando-o num **aviso** que não interrompe a
execução — diferença relevante quando o SQL está integrado a uma automação/outro sistema, já
que um erro pararia todo o processo (I).

**Constraints (restrições)** — fundindo `I`, `IFPB` e `B` (as definições coincidem, cada curso
detalha um subconjunto diferente):

- **`PRIMARY KEY`** (chave primária): identifica cada linha de forma única; não aceita valores
  nulos nem duplicados; **só pode existir uma por tabela** (B); toda `PRIMARY KEY` já é
  automaticamente `UNIQUE` (I). Pode ser combinada com **auto-incremento**
  (`AUTO_INCREMENT` no MySQL) para gerar IDs sequenciais automaticamente sem precisar informá-los
  manualmente em cada `INSERT` (B).
- **`FOREIGN KEY`** (chave estrangeira): uma coluna que referencia a `PRIMARY KEY` de outra
  tabela, criando um relacionamento entre elas e garantindo **integridade referencial** — o
  SGBD rejeita a inserção de um valor de chave estrangeira que não existe na tabela referenciada
  (B, I). A tabela referenciada (a "tabela pai") precisa existir **antes** da criação da tabela
  que a referencia (a "tabela filha") (I).
- **`NOT NULL`**: obriga que a coluna sempre tenha um valor, nunca fique em branco (I, B).
- **`UNIQUE`**: garante que não haja valores duplicados na coluna, mesmo sem ser chave primária
  (I, B) — útil para e-mail, CPF, etc.
- **`DEFAULT`**: define um valor automático quando nenhum é informado no `INSERT` (I, B).
- **`CHECK`**: valida que o valor inserido satisfaz uma condição lógica — ex:
  `CHECK (age >= 18 AND age <= 60)` rejeita idades fora da faixa (B).

O IFPB acrescenta a base teórica de *por que* essas restrições existem: são regras que
garantem que o banco de dados permaneça sempre num **estado correto/válido** — o SGBD verifica
automaticamente, a cada tentativa de atualização, se a operação viola alguma restrição definida
na criação da tabela, e rejeita a operação (sem realizar a mudança) se houver violação — seja
de chave primária (duplicidade), seja de chave estrangeira (referência a algo que não existe).

`M` documenta a mesma lógica de CRUD/constraints com exemplos em PostgreSQL (`CREATE TABLE`,
`ALTER TABLE ... ADD COLUMN`), incluindo a distinção **DDL vs. DML vs. DQL vs. DCL** já coberta
no módulo 1 (subtópico 1.3) — aqui aplicada concretamente aos comandos de criação de tabela.

---

## MÓDULO 3 — Operações Básicas, Agregação e Agrupamento 🟢

### 3.1 Operações aritméticas e funções de arredondamento

> fontes: Impressionador/MySQL (I)

Operações aritméticas básicas dentro de um `SELECT`: soma (`+`), subtração (`-`), multiplicação
(`*`), divisão (`/`) e resto de divisão (`%`). Parênteses seguem a precedência matemática normal
para cálculos compostos.

Funções de arredondamento, todas exclusivas de `I` no recorte dos módulos 1-3:

- **`ROUND(valor, casas)`**: arredonda seguindo as regras matemáticas padrão (ex: `87.149` com
  2 casas vira `87.15`, porque o dígito seguinte arredonda para cima).
- **`FLOOR(valor)`**: arredonda sempre **para baixo** (`87.149` → `87`).
- **`CEILING(valor)`**: arredonda sempre **para cima** (`87.149` → `88`).
- **`TRUNCATE(valor, casas)`**: **corta** o valor na casa decimal especificada, sem aplicar
  nenhuma regra de arredondamento matemático (`87.149` com 2 casas vira `87.14`, simplesmente
  descartando o restante — diferente do `ROUND`, que teria dado `87.15`).

### 3.2 Funções de agregação: `COUNT`/`COUNT DISTINCT`, `SUM`, `AVG`, `MIN`, `MAX`

> fontes: Impressionador/MySQL (I), IFPB, Essentials (E)

Funções de agregação calculam um resultado a partir de múltiplas linhas. Sintaxe geral (I):
`SELECT FUNCAO(coluna) AS apelido FROM tabela`.

**`COUNT`** — tem uma armadilha bem documentada em `I` e confirmada pelo IFPB: `COUNT(coluna)`
**ignora valores nulos** daquela coluna especificamente — então `COUNT(nome)` e
`COUNT(telefone)` podem dar resultados diferentes na mesma tabela, se `telefone` tiver células
nulas. Para contar o total de linhas **independente de nulos**, usa-se `COUNT(*)`, que conta
todas as linhas sem depender de nenhuma coluna específica — é a forma mais segura quando o
objetivo é simplesmente "quantas linhas existem". `COUNT(DISTINCT coluna)` conta valores
**únicos** de uma coluna, eliminando repetições antes de contar (ex: quantas marcas diferentes
existem numa tabela de produtos, mesmo que cada marca apareça várias vezes).

O IFPB detalha o mesmo comportamento do ângulo do "porquê seria fácil errar": se uma tabela de
alocações tem 6 linhas mas só 3 empregados distintos alocados (cada um em 2 PROJETOS),
`COUNT(empregado)` retorna 6 (conta a coluna, com repetição) — o resultado correto para "quantos
empregados estão alocados" é `COUNT(DISTINCT empregado)`, que retorna 3.

**`SUM`, `AVG`, `MIN`, `MAX`** — mesma lógica em `I`, `IFPB` e `E`: `SUM(coluna)` soma todos os
valores; `AVG(coluna)` calcula a média aritmética; `MIN(coluna)`/`MAX(coluna)` retornam o menor/
maior valor. O IFPB acrescenta uma regra sobre o domínio de aplicação dessas funções: `SUM` e
`AVG` só fazem sentido com tipos **numéricos**; já `MIN`/`MAX` podem ser usados com qualquer
tipo de dado que tenha noção de ordem — números, mas também texto (ordem alfabética), datas e
timestamps.

### 3.3 `GROUP BY`

> fontes: Impressionador/MySQL (I), IFPB, Master Modern SQL (M), Essentials (E)

`GROUP BY` cria agrupamentos a partir de uma tabela, permitindo aplicar uma função de agregação
**por grupo**, em vez de para a tabela inteira de uma vez. A analogia mais didática, usada por
`I`, é a de **tabela dinâmica do Excel** — quem já usou tabela dinâmica reconhece imediatamente
a mecânica: "quero o total de vendas, mas separado por loja" é exatamente o que `GROUP BY`
resolve. Sintaxe: `SELECT coluna_agrupadora, FUNCAO(outra_coluna) FROM tabela GROUP BY
coluna_agrupadora`.

Regra estrutural, enfatizada de forma idêntica por `I`, `IFPB` e `M`: **depois que se agrupa,
tudo o que aparece no `SELECT` passa a se referir aos grupos, não mais à tabela original** — por
isso só é permitido colocar no `SELECT` (a) a(s) coluna(s) usada(s) como critério de
agrupamento, ou (b) colunas envolvidas numa função de agregação (`COUNT`, `SUM`, `AVG`, `MIN`,
`MAX`). Tentar colocar qualquer outra coluna solta gera erro — o IFPB explica o motivo
conceitual: dentro de um grupo pode haver várias linhas com valores diferentes para essa outra
coluna, então não há como o SGBD saber qual delas mostrar.

É possível agrupar por **mais de uma coluna** ao mesmo tempo (I, IFPB): `GROUP BY coluna1,
coluna2` primeiro divide a tabela pelos valores da primeira coluna, e depois subdivide cada
grupo pelos valores da segunda — o IFPB visualiza isso concretamente com um exemplo de 2 grupos
por departamento, cada um subdividido em 3 grupos por faixa salarial, totalizando 6 grupos
finais.

`M` explica o mesmo mecanismo do ponto de vista de "o que acontece por trás dos panos": ao
executar `GROUP BY user_id`, o SGBD monta mentalmente uma tabela temporária, uma linha por
valor distinto da coluna de agrupamento, e vai "empilhando" cada registro original dentro do
grupo correspondente antes de aplicar a agregação sobre cada pilha.

### 3.4 `GROUP BY` + `WHERE`

> fontes: Impressionador/MySQL (I)

`WHERE` pode ser combinado com `GROUP BY` para filtrar as linhas **antes** de agrupá-las —
por exemplo, agrupar clientes por escolaridade, mas considerando só os do sexo feminino. A
ordem de execução importa e é o ponto central da aula: primeiro filtra (`WHERE`), depois agrupa
(`GROUP BY`). Sintaxe: `SELECT coluna, FUNCAO(x) FROM tabela WHERE condição GROUP BY coluna`.

### 3.5 `GROUP BY` + `HAVING`

> fontes: Impressionador/MySQL (I), IFPB, Essentials (E), Bootcamp (B)

`HAVING` filtra **depois** do agrupamento — o oposto de `WHERE`, que filtra antes. É a
diferença mais confundida por quem está aprendendo, e todas as 4 fontes convergem na mesma
regra central: **`WHERE` filtra linhas antes de agrupar; `HAVING` filtra grupos depois de
agrupar.** Sintaxe: `SELECT coluna, FUNCAO(x) FROM tabela GROUP BY coluna HAVING
FUNCAO(x) condição`.

`E` traz a explicação técnica mais precisa de **por que** `WHERE` não pode ser usado no lugar
de `HAVING` para filtrar um resultado agregado: o `WHERE` é aplicado **durante** a leitura das
linhas da tabela original, **antes** de qualquer agregação acontecer — nesse momento, um alias
como `total_gasto` (resultado de um `SUM`) **ainda não existe**, porque a soma só é calculada
depois que a filtragem de linhas termina. Tentar usar o alias agregado dentro do `WHERE`, ou
mesmo usar uma função de agregação direto no `WHERE`, gera erro (`aggregate functions are not
allowed in WHERE clause`). O `HAVING`, por rodar depois da agregação, já "conhece" o resultado
agregado e pode filtrar por ele.

O Bootcamp (B) documenta 3 erros comuns de quem está aprendendo `HAVING`, de forma didaticamente
complementar às explicações conceituais acima:

1. **Usar `HAVING` sem `GROUP BY`**: o MySQL de fato **não trava** essa consulta, e passa a
   tratar o `HAVING` quase como um `WHERE` disfarçado — mas isso é sintaticamente permissivo
   do MySQL, não uma boa prática nem o padrão SQL formal. A correção é sempre usar `WHERE` para
   filtrar linhas, `HAVING` só depois de um `GROUP BY` real.
2. **Misturar `WHERE` e `HAVING` na ordem errada** — tentar usar uma função agregada dentro do
   `WHERE` (`WHERE AVG(salario) > 60000`) dá o erro `invalid use of group function`. A ordem
   correta é sempre: `WHERE` (filtra linhas) → `GROUP BY` (agrupa) → `HAVING` (filtra grupos
   agregados).
3. **Esquecer a função de agregação dentro do próprio `HAVING`** — escrever `HAVING salario >
   50000` sem envolver `salario` numa agregação (`HAVING SUM(salario) > 50000`) dá erro porque,
   depois do agrupamento, `salario` sozinho não tem mais um valor único por grupo — é obrigatório
   agregar.

O IFPB reforça a mesma regra com um exemplo de negócio completo: agrupar PROJETOS e contar
quantos empregados estão alocados em cada um, depois usar `HAVING COUNT(*) >= 2` para mostrar
só os PROJETOS com pelo menos 2 empregados — e fecha com o mesmo par de frases que resume o
subtópico inteiro: "`WHERE` sempre filtra tuplas; `HAVING` sempre filtra grupos."
