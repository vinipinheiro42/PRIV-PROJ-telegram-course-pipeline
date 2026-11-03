> ⚠️ **LEGADO (congelado em 2026-09-09).** Este documento é do método antigo ("Top 10 cursos",
> pré-realinhamento de 02/09/2026) e cobre só 5 cursos, sem a estrutura de `GRADE_sql.md`
> (módulos por subtópico, MySQL como espinha dorsal). Não usar como fonte de estudo atual —
> ver `SINTESE_SQL_MODULOS_1_3.md` para a versão vigente. Mantido só como referência histórica
> e banco de frases já fundidas que pode ser reaproveitado ao escrever a versão nova.

# LINGUAGENS — SQL: Curso Único Sintetizado

> **Nota de metodologia:** este material funde o conteúdo dos 5 cursos do Top 10 de Linguagens (SQL Impressionador-Hashtag, Banco de Dados Relacional SQL-IFPB, Python and SQL Essentials for Data/AI/ML, Master Modern SQL and PostgreSQL, Real-World SQL Projects). Onde 2+ cursos explicavam o mesmo conceito, o texto abaixo funde os ângulos complementares numa única explicação — sem repetir a mesma ideia duas vezes. Onde um curso trouxe algo que os outros não cobriram (ex: modelo entidade-relacionamento do IFPB, tipos de dados com tamanho em bytes do Essentials, DROP vs TRUNCATE do Master, consultas avançadas do Real-World SQL Projects), esse conteúdo foi preservado e incorporado. Cada seção indica entre parênteses de qual(is) curso(s) veio a base.
>
> Os 4 primeiros cursos, sozinhos, nunca passaram de DDL/DML básico (CREATE/INSERT/UPDATE/DELETE) — nenhum chegou a ensinar `JOIN`, `GROUP BY` ou subqueries. O 5º curso (Real-World SQL Projects) é o primeiro a alcançar essa profundidade, então a Seção 11 abaixo é conteúdo inteiramente novo, sem nada para deduplicar contra as seções anteriores.

---

## 1. O que são dados e bancos de dados, e por que não basta usar Excel

*(fusão: SQL Impressionador + Banco de Dados Relacional-IFPB)*

Dado é qualquer informação que permite chegar a uma conclusão e tomar uma ação — uma curtida no Instagram, uma compra no iFood, uma transferência bancária. Isoladamente um dado não diz muita coisa, mas organizado junto de outros dados do mesmo tipo ele vira uma **tabela** (ex: todas as curtidas de todos os usuários), e um conjunto de tabelas relacionadas entre si forma um **banco de dados**. É por isso que se diz que "dados são o novo petróleo": quem tem dado organizado consegue decidir — o Instagram decide que fotos mostrar a você com base no seu histórico de curtidas, o banco decide o limite do seu cartão com base no seu histórico de consumo.

Formalmente, um banco de dados é uma coleção de dados relacionados entre si, que representa algum domínio do mundo real (uma escola, uma agência bancária, uma farmácia), é logicamente coerente (não é qualquer conjunto de dados soltos — precisa ter estrutura e significado), é projetado para um grupo definido de usuários, e tem uma finalidade específica.

**Por que não usar só Excel ou um punhado de arquivos?** Antes dos SGBDs (sistemas de gerenciamento de banco de dados) existirem, sistemas guardavam dados em arquivos separados por tipo de informação (um arquivo de clientes, um de vendas, um de estoque etc.), com a estrutura de cada arquivo definida dentro do próprio código do sistema. Isso trazia problemas sérios:

- **Redundância e inconsistência**: o mesmo dado (ex: telefone de um cliente) podia estar duplicado em vários arquivos, e nada garantia que as cópias ficassem sincronizadas — se uma era atualizada e outra não, o sistema passava a "mentir".
- **Rotinas de acesso reimplementadas na mão**: para cada arquivo, o programador tinha que escrever manualmente os subprogramas de inserir, excluir, atualizar e consultar.
- **Fragilidade em transações compostas**: uma transferência bancária envolve duas operações (debitar de um, creditar em outro) que precisam ser tratadas como uma coisa só — sem isso, uma falha no meio do caminho deixa o banco em estado inconsistente.
- **Sem índices**, as buscas eram lentas; sem controle de concorrência, múltiplos usuários acessando ao mesmo tempo geravam conflito; sem controle de acesso embutido, a segurança tinha que ser implementada do zero.
- Ferramentas como Excel/Access resolvem isso até um certo volume, mas esbarram em limites reais: uma planilha aguenta ~1.048.576 linhas, não oferece o nível de segurança que uma instituição financeira precisa, e não tem recursos de concorrência para milhares de usuários simultâneos.

O SGBD existe justamente para tirar essa responsabilidade do programador. Um SGBD oferece, entre outras coisas:

- **Catálogo autodescritivo** — você consegue consultar rapidamente quais tabelas, colunas, tipos e índices existem, sem abrir código-fonte.
- **Isolamento entre aplicação e dados** (abstração) — o programador não precisa saber como os bytes estão organizados no disco.
- **Múltiplas visões dos dados** — cada grupo de usuário enxerga só o que precisa.
- **Controle de concorrência** — garante que o banco continue correto mesmo com múltiplos usuários escrevendo ao mesmo tempo (fundamenta aplicações OLTP).
- **Verificação automática de restrições de integridade** (ex: não pode haver dois CPFs iguais, idade não pode ser negativa) — definidas uma vez na criação do banco, o SGBD garante que nunca sejam violadas.
- **Controle de redundância**, **controle de acesso/autenticação**, **otimização de consultas e índices**, **backup e recuperação** após falhas.

Isso tudo tem um custo (licença, hardware, capacitação da equipe), então nem sempre um SGBD é a escolha certa: aplicações muito simples e estáveis, sistemas de tempo real crítico (onde a camada extra do SGBD pode inviabilizar o tempo de resposta) ou sistemas embarcados com pouco espaço podem não justificar o uso de um SGBD completo.

---

## 2. O que é SQL, e por que a pergunta "aprendo SQL ou MySQL?" não faz sentido

*(fusão: SQL Impressionador + Python and SQL Essentials + Master Modern SQL)*

SQL (**S**tructured **Q**uery **L**anguage) é a linguagem padrão para manipular dados em **bancos de dados relacionais** — bancos organizados em tabelas que se relacionam entre si. Foi desenvolvida na IBM em 1977 (nome original: SEQUEL), e apesar de ter quase 50 anos, continua sendo a linguagem dominante para lidar com dados — inclusive tecnologias mais novas como Hive (sobre Hadoop/MapReduce) ou interfaces de bancos NoSQL como o DynamoDB (via PartiQL) recriam uma camada "tipo SQL" por cima delas, porque é isso que os desenvolvedores já sabem usar.

Um exemplo mínimo do que SQL permite fazer — buscar, numa tabela de vendas, apenas os produtos vendidos acima de mil reais:

```sql
SELECT * FROM vendas WHERE valor > 1000;
```

Isso já ilustra a ideia central: SQL não é "mais difícil" que uma linguagem de programação tradicional (Python, VBA), é mais restrita e simples — serve para consultar, inserir, atualizar e excluir dados em tabelas.

**A confusão mais comum de quem está começando**: "eu aprendo SQL ou MySQL? SQL ou SQL Server?" Essa pergunta não faz sentido, e a analogia mais clara é a do alfabeto — SQL é como o alfabeto (a linguagem que você usa para formar as instruções), e o SGBD (MySQL, SQL Server, PostgreSQL, Oracle) é o "caderno" onde você escreve usando esse alfabeto. Não existe decisão entre "aprender o alfabeto ou usar um caderno" — você aprende o alfabeto (SQL) para usá-lo em algum dos cadernos disponíveis (o SGBD que sua empresa usa). Todo SGBD relacional segue o padrão **ANSI SQL** (mantido pelo American National Standards Institute) — por isso, aprender SQL em um SGBD te dá a base para usar qualquer outro, com pequenos ajustes de sintaxe específicos de cada um.

O **SGBD** é o programa que armazena o banco e fornece a interface para você rodar comandos SQL contra ele. É composto essencialmente por um **servidor** (onde os dados moram fisicamente) e uma **interface** (onde você escreve os comandos). Principais SGBDs relacionais do mercado: **MySQL** (open source), **PostgreSQL** (um dos mais antigos, também open source), **SQL Server** (Microsoft) e **Oracle Database** (Oracle) — todos usam SQL, cada um com particularidades pontuais de sintaxe.

**Contexto adicional (só no Essentials, sem equivalente nos outros cursos)**: a partir dos anos 2000, com a explosão de usuários simultâneos trazida pela internet, bancos relacionais tradicionais passaram a ter dificuldade de escalar horizontalmente — isso deu origem aos bancos **NoSQL** (DynamoDB, MongoDB), que trocam algumas garantias do modelo relacional por escalabilidade. Mais recentemente surgiram bancos **NewSQL** (YugabyteDB, TiDB, CockroachDB), que tentam combinar a escalabilidade do NoSQL com a interface familiar do SQL. Isso não significa que o modelo relacional está desaparecendo — ele continua sendo o padrão dominante, especialmente para dados transacionais (OLTP).

Quem usa SQL no dia a dia: engenheiros de dados, cientistas de dados, analistas de dados, analistas de negócio, desenvolvedores de aplicação (independente da linguagem), DBAs, engenheiros de ML e desenvolvedores de BI (Power BI, Tableau) — na prática, qualquer papel que precise extrair ou manipular dados estruturados.

---

## 3. Do domínio do problema ao banco físico: modelagem e o modelo entidade-relacionamento

*(exclusivo do Banco de Dados Relacional-IFPB — nenhum dos outros 3 cursos chegou a esse nível de profundidade teórica)*

Antes de existir uma única tabela, o projeto de um banco de dados passa por etapas:

1. **Levantamento de requisitos** — conversar com os usuários/clientes para entender que consultas e relatórios eles vão precisar, e como o domínio de aplicação funciona de fato. É a etapa mais frequentemente subestimada, mas todo o resto depende da qualidade dela.
2. **Projeto conceitual** → gera o **esquema conceitual**: descreve o domínio de forma independente de como os dados serão armazenados — serve para validar o entendimento junto ao cliente. A ferramenta mais usada aqui é o **modelo entidade-relacionamento (ER)**, criado por Peter Chen em 1976 e ainda hoje o padrão de fato para modelagem conceitual.
3. **Projeto lógico** → gera o **esquema lógico**: já descreve como os dados serão organizados (no caso deste curso, no modelo relacional — tabelas). Existe um algoritmo direto ("mapeamento ER → relacional") para transformar um diagrama ER em um conjunto de tabelas.
4. **Projeto físico** → gera o **esquema físico**: define detalhes de baixo nível — como os arquivos ficam no disco, quais índices criar.

Essa separação em três esquemas (conceitual/lógico/físico) é o que dá **independência de dados**: mudar como os dados estão armazenados fisicamente no disco não exige alterar o esquema conceitual nem as visões que os usuários enxergam, porque cada camada abstrai a de baixo.

### Elementos do modelo ER

- **Entidade**: um conceito do domínio sobre o qual você quer guardar informação (ex: Empregado, Departamento, Cliente, Conta). Representada por um retângulo no diagrama. É conceitualmente parecida com uma "classe" da orientação a objetos, mas sem métodos.
- **Atributo**: uma propriedade que caracteriza uma entidade (ex: um Empregado tem matrícula, nome, salário). Atributos são classificados em três eixos independentes, e a escolha em cada eixo tem trade-offs reais:
  - **Simples vs. composto**: um atributo simples (ex: salário) não pode ser subdividido; um composto (ex: endereço → rua/número/bairro/cidade) pode. Representar como composto custa mais colunas, mas facilita muito consultas por partes específicas (ex: "todos os clientes do bairro X"); representar como simples é mais compacto, mas buscas por substring são lentas e propensas a resultado errado (ex: buscar "Souza" no endereço pode trazer "Clementino Souza" por engano).
  - **Monovalorado vs. multivalorado**: monovalorado = a instância só pode ter um valor daquele atributo (data de nascimento); multivalorado = pode ter vários (telefones, e-mails).
  - **Armazenado vs. derivado**: armazenado = o valor fica gravado fisicamente (ex: data de nascimento); derivado = calculado sob demanda a partir de outro atributo (ex: idade, calculada a partir da data de nascimento). Armazenar ganha velocidade de consulta, mas corre risco de ficar desatualizado/inconsistente se ninguém atualizar; derivar garante consistência, mas custa processamento a cada consulta. A escolha depende do custo do cálculo: cálculo caro → vale a pena armazenar; cálculo barato → geralmente compensa derivar.
  - **Atributo-chave**: identifica unicamente cada instância da entidade (ex: CPF, matrícula) — duas instâncias nunca podem ter o mesmo valor nesse atributo. É este conceito, na prática de implementação em SQL, que vira a **PRIMARY KEY** de uma tabela (ver seção 6).
  - Um atributo pode receber **valor nulo**, que tem dois sentidos possíveis: valor desconhecido (ex: tipo sanguíneo não informado) ou atributo que simplesmente não se aplica àquela instância (ex: "supervisor" nulo para quem já é o cargo mais alto).

### Os três níveis de esquema num SGBD em produção

Já dentro de um SGBD funcionando, os dados são descritos em três níveis de abstração (não confundir com as três etapas do projeto acima, embora sejam conceitos irmãos):

- **Esquema físico**: como os dados ficam gravados no disco e quais índices existem.
- **Esquema conceitual**: a estrutura das tabelas (quais colunas cada tabela tem), sem falar de armazenamento físico.
- **Esquema externo**: visões (**views**) personalizadas — recortes específicos do banco para cada grupo de usuário, geradas em tempo de execução a partir de uma consulta, sem existir fisicamente como tabela própria.

---

## 4. Objetos do banco: a hierarquia database → schema → table

*(fusão: Python and SQL Essentials, teoria + Master Modern SQL, prática no pgAdmin)*

Na prática de um SGBD, os objetos se organizam em hierarquia:

```
Database (agrupa)
  └── Schema (agrupa, dentro do database)
        └── Table / View (armazenam/exibem os dados de fato)
```

Um **database** é um agrupamento de objetos — normalmente você cria um database por aplicação/domínio de negócio (ex: um para clientes, outro para pedidos), embora nada impeça um único database para tudo. Dentro dele, um ou mais **schemas** funcionam como uma subdivisão lógica adicional — permitem, por exemplo, que duas tabelas com o mesmo nome (`table1`) coexistam sem conflito, desde que estejam em schemas diferentes; dentro do mesmo schema, os nomes de tabela precisam ser únicos. Na prática (visto no PostgreSQL via pgAdmin), todo database recém-criado já vem com um schema padrão chamado `public` — se você não especificar outro, é ali que suas tabelas caem.

A criação/alteração/remoção desses objetos (database, schema, table, view) é feita com comandos de **DDL** (Data Definition Language: `CREATE`, `ALTER`, `DROP`). Já a manipulação do conteúdo das tabelas (inserir, ler, atualizar, apagar linhas) é feita com **DML** (Data Manipulation Language). Um terceiro grupo, **DCL** (Data Control Language: `GRANT`, `REVOKE`), controla permissões de acesso por usuário.

> **Nota sobre terminologia**: as fontes usam classificações ligeiramente diferentes — um dos cursos separa **DQL** (Data Query Language, só o `SELECT`) como categoria própria, enquanto outro trata `SELECT` como parte do DML (dentro do conceito CRUD: Create/Read/Update/Delete = Insert/Select/Update/Delete). Ambas as visões são usadas no mercado; a divisão em 4 categorias (DDL/DML/DQL/DCL) é mais precisa e é a adotada neste material daqui pra frente.

---

## 5. Tipos de dados e CREATE TABLE

*(fusão: Python and SQL Essentials, teoria de tipos + Master Modern SQL, exemplo prático)*

Toda tabela relacional tem uma **estrutura rígida e predefinida**: um conjunto fixo de colunas, cada uma com um nome e um tipo de dado, definida no momento da criação da tabela (não no database nem no schema — a estrutura é sempre definida no nível da tabela). Todas as linhas seguem essa mesma estrutura; um valor pode estar ausente para uma coluna numa linha específica, mas a coluna em si sempre existe.

Sintaxe básica (exemplo simples, direto do Master Modern SQL):

```sql
CREATE TABLE cities (
    name VARCHAR(50),
    country VARCHAR(50),
    population INTEGER,
    area INTEGER
);
```

Aqui, `CREATE TABLE` é a palavra-chave (keyword), `cities` é o identificador (nome da tabela), e `name`, `country`, `population`, `area` são os campos/colunas — cada um com seu tipo.

### Principais tipos de dados (e por que o tamanho em bytes importa)

Escolher o tipo certo não é só sobre "o que cabe" — afeta diretamente o espaço em disco ocupado por milhões de linhas:

| Tipo | Uso | Tamanho |
|---|---|---|
| `SMALLINT` | inteiros pequenos (-32.768 a 32.767) | 2 bytes |
| `INTEGER` / `INT` | inteiros comuns | 4 bytes |
| `BIGINT` | inteiros muito grandes (ex: um ID de pedido que só cresce) | 8 bytes |
| `DECIMAL(p,s)` / `NUMERIC(p,s)` | valores com casas decimais exatas (ex: preço) — `p` é a precisão total de dígitos, `s` quantos ficam depois da vírgula. Ex: `DECIMAL(10,2)` = até 8 dígitos antes da vírgula, 2 depois | ~proporcional a `p` |
| `CHAR(n)` | texto de tamanho fixo `n` | `n` bytes |
| `VARCHAR(n)` | texto de tamanho variável, até `n` caracteres | 1 a `n` bytes |
| `TEXT` | texto sem limite de tamanho definido | variável |
| `DATE` | data | 4 bytes |
| `TIME` | hora (com fuso horário: 12 bytes; sem: 8 bytes) | 8–12 bytes |
| `TIMESTAMP` | data + hora combinadas | 8 bytes |
| `BOOLEAN` | verdadeiro/falso | 1 byte |

Exemplo de uma tabela de pedidos usando tipos de forma deliberada (order_id como BIGINT porque cresce indefinidamente; status como CHAR(1) porque é sempre um único caractere; discount como DECIMAL(4,2) porque desconto nunca passa de 100%):

```sql
CREATE TABLE orders (
    order_id BIGINT,
    customer_id INTEGER,
    order_date DATE,
    deliver_date DATE,
    status CHAR(1),
    price DECIMAL(10,2),
    location TEXT,
    quantity INTEGER,
    sold_by TEXT,
    discount DECIMAL(4,2)
);
```

Também é possível criar **colunas de identidade** (auto-incremento), que geram um valor automaticamente a cada nova linha inserida — muito usado para chaves primárias sequenciais:

```sql
order_id INTEGER GENERATED ALWAYS AS IDENTITY
```

(`GENERATED ALWAYS` = o valor sempre é gerado automaticamente, nunca informado manualmente; `GENERATED BY DEFAULT` permite que você informe um valor manualmente quando quiser, e só gera automaticamente se você não informar nada.)

---

## 6. Chaves e relacionamentos: PRIMARY KEY e FOREIGN KEY

*(Python and SQL Essentials — ligando de volta ao conceito de "atributo-chave" da seção 3, vindo do IFPB)*

A **chave primária** (`PRIMARY KEY`) identifica unicamente cada linha de uma tabela — é a implementação prática, em SQL, do conceito de "atributo-chave" do modelo ER (seção 3). Nenhuma tabela deve ter duas linhas com o mesmo valor de chave primária; o SGBD rejeita a inserção se isso for tentado.

```sql
CREATE TABLE orders (
    order_id BIGINT,
    customer_id INTEGER,
    ...
    CONSTRAINT orders_pk PRIMARY KEY (order_id)
);
```

Quando uma tabela precisa referenciar uma linha de outra tabela (ex: um pedido precisa saber a qual cliente ele pertence, mas os dados completos do cliente — endereço, telefone — vivem numa tabela separada), usa-se uma **chave estrangeira** (`FOREIGN KEY`): uma coluna cujo valor aponta para a chave primária de outra tabela. Essa relação entre tabelas é o que dá nome ao "banco de dados relacional", e no jargão técnico é chamada de **integridade referencial**.

```sql
CREATE TABLE orders (
    order_id BIGINT,
    customer_id INTEGER,
    ...
    CONSTRAINT orders_pk PRIMARY KEY (order_id),
    CONSTRAINT orders_fk FOREIGN KEY (customer_id)
        REFERENCES customers (customer_id)
);
```

Nessa relação, a tabela referenciada (`customers`) é chamada de **tabela pai**, e a que referencia (`orders`) de **tabela filha** — a tabela pai precisa existir (e ter as linhas necessárias) antes que você consiga criar/popular a tabela filha com aquela referência.

---

## 7. Manipulando dados: INSERT, SELECT, UPDATE, DELETE

*(Master Modern SQL — passo a passo prático usando a tabela `cities` criada na seção 5)*

Estas quatro operações formam o **CRUD** (Create/Read/Update/Delete, em termos de banco: Insert/Select/Update/Delete) — o ciclo básico de manipulação de dados dentro de uma tabela já existente.

**Inserir uma linha:**
```sql
INSERT INTO cities (name, country, population, area)
VALUES ('Delhi', 'India', 10000000, 100000);
```

Múltiplas linhas numa única instrução, separando os grupos de valores por vírgula:
```sql
INSERT INTO cities (name, country, population, area)
VALUES
    ('Delhi', 'India', 10000000, 100000),
    ('Kochi', 'India', 4000000, 100000);
```

**Consultar todos os dados de uma tabela:**
```sql
SELECT * FROM cities;
```

**Filtrar com WHERE:**
```sql
SELECT * FROM cities WHERE name = 'Kochi';
```
(atenção: strings em SQL usam aspas simples `'...'`, não aspas duplas.)

**Atualizar um valor existente:**
```sql
UPDATE cities
SET population = 5000000
WHERE name = 'Kochi';
```

**Excluir uma linha:**
```sql
DELETE FROM cities WHERE name = 'Kochi';
```

Em todos os casos de `UPDATE` e `DELETE`, o `WHERE` é o que decide **quais** linhas são afetadas — omitir o `WHERE` num `UPDATE`/`DELETE` afeta a tabela inteira, então é um dos erros mais comuns e mais perigosos de quem está começando.

---

## 8. Removendo estruturas: DROP vs. TRUNCATE

*(exclusivo do Master Modern SQL — nenhum dos outros cursos chegou a essa distinção)*

Existem duas formas de "esvaziar" uma tabela, com efeitos bem diferentes:

- **`DROP TABLE nome;`** — apaga as linhas **e** a própria estrutura da tabela (colunas, tipos, tudo). Depois de um `DROP`, a tabela deixa de existir; para voltar a usá-la, é preciso recriá-la do zero com `CREATE TABLE`.
- **`TRUNCATE TABLE nome;`** — apaga todas as linhas, mas **mantém a estrutura** da tabela intacta (colunas e tipos continuam lá, só que vazios).

Use `TRUNCATE` quando quiser "zerar" os dados sem perder a definição da tabela; use `DROP` quando realmente quiser eliminar a tabela do banco.

---

## 9. Alterando estruturas: ALTER TABLE

*(fusão: Python and SQL Essentials, breadth completo + Master Modern SQL, exemplo simples)*

Depois que uma tabela já existe (e possivelmente já tem dados), `ALTER TABLE` permite modificar sua estrutura sem precisar recriá-la:

```sql
-- adicionar uma coluna nova
ALTER TABLE products ADD COLUMN brand VARCHAR(50);

-- remover uma coluna
ALTER TABLE products DROP COLUMN brand;

-- mudar o tipo de uma coluna já existente
ALTER TABLE orders ALTER COLUMN status TYPE CHAR(1);

-- renomear uma coluna
ALTER TABLE products RENAME COLUMN brand TO manufacturer;
```

Também é possível alterar restrições (ex: tornar um valor único) e outras propriedades da coluna pelo mesmo comando — o ponto central é que `ALTER TABLE` é a ferramenta para evoluir uma estrutura já em produção, sem perder os dados que já estão lá dentro.

---

## 10. Ambiente de trabalho: dois caminhos válidos de setup

*(Python and SQL Essentials, caminho cloud/AWS + Master Modern SQL, caminho local — apresentados como alternativas, não como conteúdo redundante)*

Os dois cursos usaram abordagens diferentes e não-conflitantes para montar o ambiente prático — vale escolher conforme o objetivo:

- **Local, simples (recomendado para aprender)**: instalar o PostgreSQL localmente + **pgAdmin** (interface gráfica de administração). Criar um database, escrever e rodar SQL diretamente na "query tool" do pgAdmin. É o caminho mais rápido para praticar sem depender de nuvem/custo.
- **Cloud, estilo produção (para quem já quer se familiarizar com o ambiente real de trabalho)**: subir uma instância EC2 (AWS) como máquina cliente, instalar o cliente `psql` nela, e provisionar um banco **Aurora PostgreSQL Serverless** como servidor. A comunicação acontece via rede, num modelo cliente-servidor real — mais próximo do que se encontra numa empresa, mas exige conta AWS e tem custo associado (mesmo que baixo, no tier serverless mínimo).

Em ambos os casos, o cliente (onde você digita o SQL) e o servidor de banco de dados (onde os dados moram e o SQL é de fato executado) são componentes logicamente separados, mesmo quando rodam na mesma máquina física, como no caso local.

---

## 11. AULA 11 — Queries e Seleção de Dados em SQL

> **Nota de correção pedagógica (2026-08-28):** a versão anterior desta seção pulava direto para `GROUP BY` sem nunca ensinar `SELECT` básico, `WHERE`, `ORDER BY` ou `LIMIT` — um gap grave, porque `GROUP BY` depende conceitualmente de todos esses fundamentos. Esta é uma reescrita completa, do zero absoluto (alguém que nunca viu uma linha de SQL) até o nível avançado, seguindo a estrutura de aula-documentação: cada subtópico traz teoria com fonte, uma analogia, e 15 exemplos (5 básicos, 5 intermediários, 5 avançados). Fontes usadas: documentação oficial do PostgreSQL ([postgresql.org/docs](https://www.postgresql.org/docs/current/)), o padrão SQL ANSI (via a mesma documentação, que segue o padrão de perto), e os 5 cursos já sintetizados nas seções anteriores deste notebook.
>
> **Sobre os blocos de código:** este notebook não tem runtime SQL — os blocos abaixo são **exemplos de sintaxe para leitura e estudo**, não células executáveis. Para rodar de verdade, use o ambiente local (Seção 10: PostgreSQL + pgAdmin).

---

### 11.1 SELECT básico — o "Hello World" do SQL

**[CONTEÚDO TEÓRICO]** `SELECT` é a instrução central da linguagem SQL — é o comando de **DQL** (Data Query Language, Seção 4) usado para ler dados de uma ou mais tabelas. Segundo a documentação oficial do PostgreSQL (seção *Queries*, [postgresql.org/docs/current/queries-overview.html](https://www.postgresql.org/docs/current/queries-overview.html)), uma consulta SQL é processada por um "pipeline" de cláusulas — a tabela de origem é lida primeiro (`FROM`), depois filtrada (`WHERE`), depois as colunas de saída são escolhidas (`SELECT`) — mas na hora de *escrever*, a ordem do texto é sempre `SELECT` primeiro, `FROM` depois. Todo `SELECT` produz como resultado uma **tabela nova** (mesmo que temporária, só existindo enquanto a consulta roda) — nunca modifica a tabela original. Por isso `SELECT` é seguro de rodar quantas vezes quiser: ele só lê, nunca escreve (diferente de `UPDATE`/`DELETE`, vistos na Seção 7).

**[ANALOGIA]** Pense numa tabela como uma planilha gigante guardada num arquivário. `SELECT *` é pedir "me dá uma fotocópia da planilha inteira, todas as colunas, todas as linhas". Já `SELECT coluna1, coluna2` é pedir "me dá só as colunas de nome e idade dessa planilha — não preciso do resto".

#### 11.1.1 SELECT * (selecionar tudo)

**[CONTEÚDO TEÓRICO]** O asterisco (`*`) é um coringa que significa "todas as colunas da tabela, na ordem em que foram definidas no `CREATE TABLE`" (Seção 5). É a forma mais simples de olhar o conteúdo de uma tabela, mas tem um custo: em tabelas largas (muitas colunas) ou grandes (muitas linhas), trazer tudo é desperdício de processamento e rede — por isso, em código de produção, evita-se `SELECT *` e prefere-se nomear as colunas necessárias (11.1.2).

**[ANALOGIA]** É como abrir a gaveta de documentos e pegar a pasta inteira, sem separar antes o que você realmente precisa ler.

**5 exemplos básicos:**
```sql
SELECT * FROM clientes;                    -- 1. todas as colunas, todas as linhas de "clientes"
SELECT * FROM produtos;                    -- 2. mesma ideia, tabela "produtos"
SELECT * FROM pedidos;                     -- 3. útil para "dar uma olhada" numa tabela nova
SELECT * FROM funcionarios;                -- 4. primeira coisa a rodar ao explorar um banco novo
SELECT * FROM vendas;                      -- 5. confirma que os dados foram inseridos corretamente (ver Seção 7)
```

**5 exemplos intermediários** (combinando com outras cláusulas já vistas em seções anteriores):
```sql
SELECT * FROM clientes WHERE cidade = 'São Paulo';         -- 1. * + filtro (WHERE, ver 11.2)
SELECT * FROM produtos ORDER BY preco DESC;                 -- 2. * + ordenação (ver 11.3.1)
SELECT * FROM pedidos LIMIT 10;                              -- 3. * + limite de linhas (ver 11.3.2)
SELECT * FROM funcionarios WHERE salario > 5000;             -- 4. * + condição numérica
SELECT p.* FROM produtos AS p WHERE p.estoque = 0;            -- 5. * com alias de tabela (prefixa a origem)
```

**5 exemplos avançados:**
```sql
SELECT * FROM clientes c JOIN pedidos p ON c.id = p.cliente_id;   -- 1. * após JOIN traz colunas das 2 tabelas
SELECT * FROM (SELECT * FROM produtos WHERE preco > 100) AS caros; -- 2. * dentro de uma subquery (ver Seção 12.4)
EXPLAIN SELECT * FROM vendas;                                       -- 3. plano de execução — mostra o custo real de "trazer tudo"
SELECT * FROM information_schema.columns WHERE table_name = 'clientes'; -- 4. * sobre uma view de metadados do próprio banco
SELECT * FROM clientes FOR UPDATE;                                   -- 5. * combinado com trava de linha (uso avançado em transações)
```

#### 11.1.2 SELECT colunas específicas

**[CONTEÚDO TEÓRICO]** Em vez do coringa `*`, é possível listar exatamente quais colunas devem aparecer no resultado, separadas por vírgula, na ordem desejada (que não precisa ser a mesma do `CREATE TABLE`). Isso é chamado, na documentação do PostgreSQL, de *"target list"* — a lista de expressões de saída da consulta. Cada item da lista pode ser uma coluna, uma expressão calculada (ex: `preco * 1.1`), ou uma função.

**[ANALOGIA]** É pedir ao arquivista "não preciso da pasta inteira — só me traga o nome e o telefone de cada cliente, o resto eu não uso agora".

**5 exemplos básicos:**
```sql
SELECT nome FROM clientes;                          -- 1. só a coluna nome
SELECT nome, email FROM clientes;                     -- 2. duas colunas
SELECT nome, cidade, estado FROM clientes;             -- 3. três colunas
SELECT produto, preco FROM produtos;                    -- 4. mudando de tabela
SELECT id, data_pedido FROM pedidos;                     -- 5. colunas de identificação e data
```

**5 exemplos intermediários:**
```sql
SELECT nome, salario * 12 FROM funcionarios;                 -- 1. expressão calculada (salário anual)
SELECT nome, preco, preco * 0.9 FROM produtos;                -- 2. coluna + coluna calculada (desconto de 10%)
SELECT UPPER(nome) FROM clientes;                               -- 3. função de texto aplicada à coluna
SELECT nome, cidade FROM clientes WHERE estado = 'SP';           -- 4. colunas + filtro (WHERE, 11.2)
SELECT nome FROM clientes ORDER BY nome;                          -- 5. colunas + ordenação alfabética (11.3.1)
```

**5 exemplos avançados:**
```sql
SELECT nome, CASE WHEN salario > 5000 THEN 'alto' ELSE 'baixo' END FROM funcionarios; -- 1. CASE dentro da lista de colunas
SELECT nome, (SELECT COUNT(*) FROM pedidos WHERE cliente_id = c.id) FROM clientes c;    -- 2. subquery escalar como coluna
SELECT nome, ROW_NUMBER() OVER (ORDER BY salario DESC) FROM funcionarios;                 -- 3. função de janela (window function)
SELECT DISTINCT cidade FROM clientes;                                                      -- 4. DISTINCT remove linhas duplicadas do resultado
SELECT nome, salario, salario - AVG(salario) OVER () FROM funcionarios;                     -- 5. comparação com a média geral, sem GROUP BY
```

#### 11.1.3 Alias de coluna (AS)

**[CONTEÚDO TEÓRICO]** `AS` renomeia uma coluna (ou expressão) só para o resultado da consulta — não altera o nome real da coluna na tabela. Segundo a documentação do PostgreSQL, `AS` é opcional (pode-se escrever só um espaço entre a expressão e o novo nome), mas usá-lo explicitamente deixa a consulta mais legível. É essencial quando a coluna de saída é uma expressão calculada (ex: `preco * 1.1`), que sem alias apareceria no resultado com um nome ilegível gerado automaticamente pelo banco.

**[ANALOGIA]** É colocar uma etiqueta melhor na fotocópia antes de entregá-la — o documento original na gaveta continua com o nome de antes, só a cópia que você está usando agora tem o rótulo novo.

**5 exemplos básicos:**
```sql
SELECT nome AS nome_cliente FROM clientes;              -- 1. renomeando uma coluna simples
SELECT preco AS valor FROM produtos;                     -- 2. outro exemplo simples
SELECT email AS contato FROM clientes;                     -- 3. nome mais descritivo pro contexto
SELECT id AS codigo FROM produtos;                           -- 4. renomeando um identificador
SELECT data_pedido AS data FROM pedidos;                       -- 5. encurtando o nome
```

**5 exemplos intermediários:**
```sql
SELECT preco * 1.1 AS preco_com_imposto FROM produtos;             -- 1. alias numa expressão calculada
SELECT nome, salario * 12 AS salario_anual FROM funcionarios;        -- 2. mistura coluna simples + calculada com alias
SELECT COUNT(*) AS total_produtos FROM produtos;                       -- 3. alias numa função de agregação (prévia da 11.4)
SELECT UPPER(nome) AS nome_maiusculo FROM clientes;                      -- 4. alias numa função de texto
SELECT nome AS "Nome do Cliente" FROM clientes;                            -- 5. alias com espaço precisa de aspas duplas
```

**5 exemplos avançados:**
```sql
SELECT c.nome AS cliente, p.produto AS item FROM clientes c JOIN pedidos p ON c.id = p.cliente_id; -- 1. alias em JOIN pra evitar ambiguidade
WITH vendas_2024 AS (SELECT * FROM vendas WHERE ano = 2024) SELECT * FROM vendas_2024;                -- 2. alias de uma CTE inteira (ver Seção 12.3)
SELECT nome, salario, RANK() OVER (ORDER BY salario DESC) AS posicao FROM funcionarios;                 -- 3. alias numa window function
SELECT preco, CASE WHEN preco > 100 THEN 'caro' ELSE 'barato' END AS faixa FROM produtos;                 -- 4. alias no resultado de um CASE
SELECT t1.nome AS nome1, t2.nome AS nome2 FROM clientes t1, clientes t2 WHERE t1.id <> t2.id;               -- 5. dois alias da mesma tabela (self-join)
```

---

### 11.2 Filtrando dados com WHERE — a peneira do SQL

**[CONTEÚDO TEÓRICO]** `WHERE` restringe **quais linhas** entram no resultado, avaliando uma condição (uma expressão que retorna verdadeiro, falso, ou desconhecido — `NULL`) para cada linha da tabela **antes** de aplicar o `SELECT`. Segundo a documentação do PostgreSQL ([postgresql.org/docs/current/queries-table-expressions.html](https://www.postgresql.org/docs/current/queries-table-expressions.html)), o `WHERE` é avaliado logo depois do `FROM`, e só as linhas em que a condição é verdadeira sobrevivem para as etapas seguintes. É diferente do `HAVING` (visto em 11.4.3), que filtra depois do agrupamento — `WHERE` sempre atua sobre linhas individuais da tabela original.

**[ANALOGIA]** Imagine uma peneira de cozinha: você despeja a tabela inteira (todas as linhas) por cima, e só passa pelos furos aquilo que satisfaz a condição — o resto fica retido e não aparece no resultado final.

#### 11.2.1 Operadores de comparação (=, <>, >, <, >=, <=)

**[CONTEÚDO TEÓRICO]** São os operadores mais básicos de comparação entre um valor de coluna e um valor de referência. `=` testa igualdade (não confundir com `==` de linguagens de programação — em SQL é um único `=`); `<>` (ou `!=`, aceito no PostgreSQL) testa diferença; `>`, `<`, `>=`, `<=` comparam ordem (numérica, de data, ou alfabética, dependendo do tipo de dado da coluna — ver Seção 5).

**[ANALOGIA]** É a mesma lógica de comparar dois números numa balança: pesa dos dois lados e decide se é igual, maior ou menor — só que aqui a balança decide se aquela linha passa pela peneira ou não.

**5 exemplos básicos:**
```sql
SELECT * FROM clientes WHERE cidade = 'São Paulo';    -- 1. igualdade de texto
SELECT * FROM produtos WHERE preco > 50;                -- 2. maior que
SELECT * FROM produtos WHERE preco < 50;                  -- 3. menor que
SELECT * FROM funcionarios WHERE salario >= 3000;           -- 4. maior ou igual
SELECT * FROM pedidos WHERE status <> 'cancelado';             -- 5. diferente de
```

**5 exemplos intermediários:**
```sql
SELECT nome, preco FROM produtos WHERE preco <= 100;                       -- 1. combinando com SELECT de colunas (11.1.2)
SELECT * FROM pedidos WHERE data_pedido > '2026-01-01';                      -- 2. comparação de data
SELECT nome FROM funcionarios WHERE data_admissao < '2020-01-01';             -- 3. funcionários antigos
SELECT * FROM produtos WHERE estoque = 0;                                       -- 4. produtos zerados
SELECT * FROM clientes WHERE id >= 100 AND id <= 200;                             -- 5. prévia de intervalo (formalizado em BETWEEN, 11.2.3)
```

**5 exemplos avançados:**
```sql
SELECT * FROM produtos WHERE preco > (SELECT AVG(preco) FROM produtos);        -- 1. comparação com subquery escalar (ver Seção 12.4)
SELECT * FROM funcionarios f WHERE f.salario > (SELECT AVG(salario) FROM funcionarios WHERE departamento = f.departamento); -- 2. subquery correlacionada
SELECT * FROM pedidos WHERE EXTRACT(YEAR FROM data_pedido) = 2026;                 -- 3. comparação sobre valor extraído de uma data
SELECT * FROM produtos WHERE preco::text = '100';                                    -- 4. comparação com conversão de tipo explícita (cast)
SELECT * FROM vendas WHERE valor > ALL (SELECT valor FROM vendas WHERE regiao = 'Sul'); -- 5. comparação com ALL sobre um conjunto de valores
```

#### 11.2.2 Operadores lógicos (AND, OR, NOT)

**[CONTEÚDO TEÓRICO]** Combinam múltiplas condições numa única cláusula `WHERE`. `AND` exige que **todas** as condições sejam verdadeiras; `OR` exige que **pelo menos uma** seja verdadeira; `NOT` inverte o resultado de uma condição. Parênteses controlam a ordem de avaliação quando `AND` e `OR` são misturados — sem parênteses, o SQL avalia `AND` antes de `OR` (mesma precedência de "multiplicação antes de soma" na matemática), o que é uma fonte comum de bugs sutis.

**[ANALOGIA]** `AND` é como pedir num restaurante "quero um prato que seja vegetariano **e** sem glúten" — as duas condições têm que valer ao mesmo tempo. `OR` é "aceito vegetariano **ou** sem glúten, qualquer um dos dois já resolve".

**5 exemplos básicos:**
```sql
SELECT * FROM clientes WHERE cidade = 'São Paulo' AND estado = 'SP';   -- 1. AND simples
SELECT * FROM produtos WHERE categoria = 'eletronico' OR categoria = 'informatica'; -- 2. OR simples
SELECT * FROM funcionarios WHERE NOT ativo;                              -- 3. NOT sobre coluna booleana
SELECT * FROM pedidos WHERE status = 'pendente' AND valor > 100;           -- 4. AND com condições de tipos diferentes
SELECT * FROM produtos WHERE preco > 500 OR estoque = 0;                     -- 5. OR combinando critérios distintos
```

**5 exemplos intermediários:**
```sql
SELECT * FROM clientes WHERE (cidade = 'SP' OR cidade = 'RJ') AND ativo = true; -- 1. parênteses controlando precedência
SELECT * FROM produtos WHERE preco > 100 AND preco < 500;                          -- 2. faixa manual (prévia de BETWEEN)
SELECT * FROM funcionarios WHERE departamento = 'TI' AND NOT (salario < 3000);       -- 3. NOT com parênteses
SELECT * FROM pedidos WHERE (status = 'entregue' OR status = 'enviado') AND valor > 50; -- 4. combinação tripla
SELECT * FROM clientes WHERE cidade <> 'SP' AND cidade <> 'RJ';                          -- 5. exclusão de múltiplos valores (prévia de NOT IN)
```

**5 exemplos avançados:**
```sql
SELECT * FROM produtos WHERE (categoria = 'A' AND preco > 100) OR (categoria = 'B' AND preco > 50); -- 1. lógica condicional por grupo
SELECT * FROM funcionarios WHERE salario > 3000 AND EXISTS (SELECT 1 FROM dependentes d WHERE d.func_id = funcionarios.id); -- 2. AND com EXISTS
SELECT * FROM vendas WHERE (regiao = 'Sul' OR regiao = 'Sudeste') AND valor > (SELECT AVG(valor) FROM vendas); -- 3. lógico + subquery
SELECT * FROM pedidos WHERE NOT EXISTS (SELECT 1 FROM itens_pedido i WHERE i.pedido_id = pedidos.id); -- 4. NOT EXISTS (pedidos sem item)
SELECT * FROM clientes WHERE ativo AND (ultima_compra IS NULL OR ultima_compra < CURRENT_DATE - INTERVAL '1 year'); -- 5. lógica combinada com data relativa
```

#### 11.2.3 BETWEEN, IN, LIKE, IS NULL

**[CONTEÚDO TEÓRICO]** Quatro operadores especializados que tornam filtros comuns mais legíveis que a combinação manual de `AND`/`OR`: `BETWEEN a AND b` testa se um valor está num intervalo fechado (inclui as duas pontas); `IN (lista)` testa se um valor está presente numa lista, substituindo várias condições `OR coluna = valor`; `LIKE 'padrão'` compara texto por padrão, usando `%` (qualquer sequência de caracteres) e `_` (um único caractere) como coringas; `IS NULL` / `IS NOT NULL` testa ausência de valor — segundo a documentação do PostgreSQL, `NULL` nunca é igual a nada, nem a si mesmo (`NULL = NULL` retorna `NULL`, não `true`), por isso `= NULL` nunca funciona e é obrigatório usar `IS NULL`.

**[ANALOGIA]** `BETWEEN` é como pedir "roupas de tamanho entre P e G" numa loja — inclui P, M e G. `IN` é apontar numa lista de sabores "quero morango, ou chocolate, ou baunilha" em vez de perguntar sabor por sabor. `LIKE` é uma busca de "encontrar palavra" com curinga, como no Google. `IS NULL` é perguntar "esse campo do formulário ficou em branco?" — que é diferente de perguntar se ele tem o valor zero ou texto vazio.

**5 exemplos básicos:**
```sql
SELECT * FROM produtos WHERE preco BETWEEN 50 AND 200;      -- 1. BETWEEN simples
SELECT * FROM clientes WHERE cidade IN ('SP', 'RJ', 'MG');     -- 2. IN com lista de textos
SELECT * FROM clientes WHERE nome LIKE 'Ana%';                   -- 3. LIKE começa com "Ana"
SELECT * FROM pedidos WHERE data_entrega IS NULL;                  -- 4. IS NULL — ainda não entregue
SELECT * FROM funcionarios WHERE telefone IS NOT NULL;                -- 5. IS NOT NULL — tem telefone cadastrado
```

**5 exemplos intermediários:**
```sql
SELECT * FROM produtos WHERE preco NOT BETWEEN 50 AND 200;              -- 1. negação de BETWEEN
SELECT * FROM pedidos WHERE status NOT IN ('cancelado', 'devolvido');     -- 2. negação de IN
SELECT * FROM clientes WHERE email LIKE '%@gmail.com';                       -- 3. LIKE termina com domínio específico
SELECT * FROM produtos WHERE nome LIKE '_amiseta';                              -- 4. underscore = exatamente 1 caractere qualquer
SELECT * FROM pedidos WHERE data_entrega IS NULL AND status = 'enviado';           -- 5. IS NULL combinado com outra condição
```

**5 exemplos avançados:**
```sql
SELECT * FROM produtos WHERE preco BETWEEN (SELECT MIN(preco) FROM produtos) AND (SELECT AVG(preco) FROM produtos); -- 1. BETWEEN com subqueries nas pontas
SELECT * FROM clientes WHERE id IN (SELECT cliente_id FROM pedidos WHERE valor > 1000); -- 2. IN com subquery (lista dinâmica)
SELECT * FROM produtos WHERE nome ILIKE '%notebook%';                                     -- 3. ILIKE — versão case-insensitive do LIKE (extensão PostgreSQL)
SELECT * FROM funcionarios WHERE gerente_id IS NULL;                                        -- 4. IS NULL modelando hierarquia (quem não tem gerente = topo da cadeia, eco da Seção 3)
SELECT * FROM clientes WHERE nome SIMILAR TO '(Ana|Carla)%';                                  -- 5. SIMILAR TO — padrão com expressão regular simplificada (recurso avançado do PostgreSQL)
```

---

### 11.3 Ordenando e limitando resultados

**[CONTEÚDO TEÓRICO]** Sem `ORDER BY`, a documentação do PostgreSQL é explícita: **a ordem das linhas retornadas não é garantida** — o banco pode devolver na ordem que for mais eficiente internamente, que pode mudar entre execuções da mesma consulta. `ORDER BY` impõe uma ordem explícita, por uma ou mais colunas, crescente (`ASC`, padrão) ou decrescente (`DESC`). `LIMIT` (PostgreSQL/MySQL) — ou `TOP` no SQL Server, ou `FETCH FIRST n ROWS ONLY` no padrão SQL ANSI — restringe quantas linhas do resultado (já ordenado ou não) são de fato retornadas.

**[ANALOGIA]** `ORDER BY` é organizar uma pilha de provas por nota, da maior para a menor, antes de entregar o resultado. `LIMIT` é pedir só "me mostra as 3 primeiras da pilha já organizada" — sem ordenar antes, "as 3 primeiras" seria arbitrário e sem sentido prático.

#### 11.3.1 ORDER BY

**5 exemplos básicos:**
```sql
SELECT * FROM produtos ORDER BY preco;                 -- 1. ordem crescente (padrão, ASC implícito)
SELECT * FROM produtos ORDER BY preco DESC;               -- 2. ordem decrescente explícita
SELECT * FROM clientes ORDER BY nome;                        -- 3. ordem alfabética
SELECT * FROM pedidos ORDER BY data_pedido DESC;                -- 4. mais recentes primeiro
SELECT * FROM funcionarios ORDER BY salario DESC;                  -- 5. maiores salários primeiro
```

**5 exemplos intermediários:**
```sql
SELECT * FROM funcionarios ORDER BY departamento, salario DESC;   -- 1. múltiplas colunas (agrupa visualmente por depto, ordena salário dentro de cada um)
SELECT * FROM produtos WHERE categoria = 'eletronico' ORDER BY preco; -- 2. WHERE + ORDER BY combinados
SELECT nome, preco * 1.1 AS preco_final FROM produtos ORDER BY preco_final DESC; -- 3. ordenar por uma coluna calculada com alias (11.1.3)
SELECT * FROM clientes ORDER BY cidade ASC, nome ASC;                 -- 4. ASC explícito em ambas
SELECT * FROM pedidos ORDER BY status, data_pedido DESC;                -- 5. ordem mista entre colunas
```

**5 exemplos avançados:**
```sql
SELECT * FROM produtos ORDER BY CASE WHEN estoque = 0 THEN 1 ELSE 0 END, preco; -- 1. ordenação condicional via CASE (zerados por último)
SELECT nome, salario FROM funcionarios ORDER BY salario DESC NULLS LAST;          -- 2. controle explícito de posição dos NULLs
SELECT * FROM produtos ORDER BY 2;                                                  -- 3. ordenar pela posição da coluna na lista do SELECT (não recomendado em produção, mas válido)
SELECT nome, RANK() OVER (ORDER BY salario DESC) FROM funcionarios ORDER BY 2;         -- 4. ORDER BY combinado com window function (11.1.2)
SELECT * FROM produtos ORDER BY nome COLLATE "pt-BR-x-icu";                              -- 5. ordenação sensível a acentuação/idioma (collation, eco da Seção 4)
```

#### 11.3.2 LIMIT e ordenação combinada

**5 exemplos básicos:**
```sql
SELECT * FROM produtos LIMIT 5;                            -- 1. as 5 primeiras linhas (ordem não garantida sem ORDER BY!)
SELECT * FROM clientes ORDER BY nome LIMIT 10;                -- 2. LIMIT sempre combinado com ORDER BY na prática
SELECT * FROM produtos ORDER BY preco DESC LIMIT 3;               -- 3. top 3 mais caros
SELECT * FROM pedidos ORDER BY data_pedido DESC LIMIT 1;            -- 4. pedido mais recente
SELECT * FROM funcionarios ORDER BY salario DESC LIMIT 5;              -- 5. os 5 salários mais altos
```

**5 exemplos intermediários:**
```sql
SELECT * FROM produtos ORDER BY preco DESC LIMIT 5 OFFSET 5;   -- 1. OFFSET pula as 5 primeiras — paginação (2ª página)
SELECT * FROM produtos WHERE categoria = 'eletronico' ORDER BY preco DESC LIMIT 3; -- 2. WHERE + ORDER BY + LIMIT juntos
SELECT * FROM clientes ORDER BY nome LIMIT 20 OFFSET 40;             -- 3. página 3 de resultados (20 por página)
SELECT * FROM produtos ORDER BY preco LIMIT 1;                          -- 4. o mais barato
SELECT nome, preco FROM produtos ORDER BY preco DESC LIMIT 10;             -- 5. top 10 com colunas específicas (11.1.2)
```

**5 exemplos avançados:**
```sql
SELECT * FROM produtos ORDER BY preco DESC FETCH FIRST 5 ROWS ONLY;    -- 1. sintaxe padrão SQL ANSI (equivalente ao LIMIT do Postgres)
SELECT * FROM produtos ORDER BY preco DESC FETCH FIRST 5 ROWS WITH TIES; -- 2. WITH TIES inclui empates no valor de corte
SELECT DISTINCT ON (categoria) * FROM produtos ORDER BY categoria, preco DESC; -- 3. DISTINCT ON — "o mais caro de cada categoria", sem GROUP BY (recurso PostgreSQL)
SELECT *, ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY preco DESC) AS posicao FROM produtos; -- 4. equivalente com window function + filtro externo (WHERE posicao = 1)
SELECT * FROM produtos TABLESAMPLE SYSTEM (10);                            -- 5. amostragem aleatória de ~10% das linhas (uso avançado, não é LIMIT determinístico)
```

---

### 11.4 GROUP BY e agregação: "para cada grupo, calcule um resumo"

**[CONTEÚDO TEÓRICO]** Com `SELECT`, `WHERE`, `ORDER BY` e `LIMIT` já cobertos, `GROUP BY` se torna natural: ele reorganiza as linhas filtradas em **grupos** (um grupo por valor distinto da coluna de agrupamento) e permite calcular, para cada grupo, um valor-resumo via **função de agregação**. Regra formal da documentação do PostgreSQL: qualquer coluna do `SELECT` que não esteja dentro de uma função de agregação **precisa** aparecer no `GROUP BY` — senão o banco não sabe qual das várias linhas daquele grupo mostrar para essa coluna, e recusa a consulta com erro.

**[ANALOGIA]** Se `WHERE` é a peneira, `GROUP BY` é separar o conteúdo já peneirado em pilhas por categoria (ex: uma pilha por cidade) e, para cada pilha, calcular um número (quantos itens tem, qual o total, qual a média) — em vez de olhar item por item, você olha pilha por pilha.

#### 11.4.1 Funções de agregação (COUNT, SUM, AVG, MIN, MAX)

**[CONTEÚDO TEÓRICO]** Funções de agregação recebem **múltiplas linhas** e devolvem **um único valor**. As cinco mais usadas, segundo a documentação do PostgreSQL (seção *Aggregate Functions*): `COUNT(*)` conta linhas; `COUNT(coluna)` conta valores não-nulos daquela coluna; `SUM` soma; `AVG` calcula média; `MIN`/`MAX` retornam o menor/maior valor. Usadas sozinhas (sem `GROUP BY`), agregam a tabela inteira num único resultado; combinadas com `GROUP BY` (11.4.2), agregam por grupo.

**[ANALOGIA]** É a calculadora que soma todas as notas fiscais de uma gaveta e te dá um número só no final — em vez de você ler nota por nota, ela processa a pilha inteira e devolve o total.

**5 exemplos básicos:**
```sql
SELECT COUNT(*) FROM clientes;              -- 1. quantos clientes existem
SELECT SUM(preco) FROM produtos;              -- 2. soma de todos os preços
SELECT AVG(salario) FROM funcionarios;          -- 3. salário médio
SELECT MIN(preco) FROM produtos;                  -- 4. produto mais barato (só o valor)
SELECT MAX(salario) FROM funcionarios;               -- 5. maior salário
```

**5 exemplos intermediários:**
```sql
SELECT COUNT(*) FROM pedidos WHERE status = 'entregue';        -- 1. agregação + WHERE (filtra antes de contar)
SELECT SUM(preco * quantidade) FROM itens_pedido;                 -- 2. soma de uma expressão calculada
SELECT COUNT(DISTINCT cidade) FROM clientes;                        -- 3. COUNT com DISTINCT — cidades únicas
SELECT AVG(preco) AS preco_medio FROM produtos WHERE categoria = 'eletronico'; -- 4. agregação + WHERE + alias (11.1.3)
SELECT MAX(preco) - MIN(preco) AS amplitude FROM produtos;            -- 5. combinando duas agregações numa expressão
```

**5 exemplos avançados:**
```sql
SELECT COUNT(*) FILTER (WHERE status = 'entregue') AS entregues, COUNT(*) FILTER (WHERE status = 'cancelado') AS cancelados FROM pedidos; -- 1. FILTER — múltiplas contagens condicionais numa só consulta
SELECT PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY salario) AS mediana FROM funcionarios; -- 2. mediana (função estatística avançada)
SELECT STRING_AGG(nome, ', ') FROM clientes WHERE cidade = 'SP';            -- 3. concatena valores de texto de várias linhas numa string só
SELECT COUNT(*), SUM(preco) FILTER (WHERE preco > 100) FROM produtos;          -- 4. combinando COUNT geral com SUM condicional
SELECT VARIANCE(salario), STDDEV(salario) FROM funcionarios;                     -- 5. variância e desvio-padrão (estatística, eco da área Estatística)
```

#### 11.4.2 GROUP BY

**5 exemplos básicos:**
```sql
SELECT cidade, COUNT(*) FROM clientes GROUP BY cidade;             -- 1. quantos clientes por cidade
SELECT categoria, SUM(preco) FROM produtos GROUP BY categoria;        -- 2. soma de preço por categoria
SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento; -- 3. salário médio por departamento
SELECT status, COUNT(*) FROM pedidos GROUP BY status;                     -- 4. quantidade de pedidos por status
SELECT cidade, MAX(preco) FROM produtos p JOIN clientes c ON p.vendedor_id = c.id GROUP BY cidade; -- 5. agregação após JOIN (eco da Seção 12.3)
```

**5 exemplos intermediários:**
```sql
SELECT cidade, COUNT(*) AS total FROM clientes GROUP BY cidade ORDER BY total DESC; -- 1. GROUP BY + ORDER BY pelo resultado agregado
SELECT categoria, AVG(preco) FROM produtos WHERE estoque > 0 GROUP BY categoria;       -- 2. WHERE antes do GROUP BY (filtra linhas, depois agrupa)
SELECT departamento, cargo, COUNT(*) FROM funcionarios GROUP BY departamento, cargo;      -- 3. GROUP BY em múltiplas colunas (Seção 12.1, combinado com CASE)
SELECT EXTRACT(MONTH FROM data_pedido) AS mes, SUM(valor) FROM pedidos GROUP BY mes;         -- 4. agrupando por parte de uma data
SELECT cidade, COUNT(*) FROM clientes GROUP BY cidade LIMIT 5;                                 -- 5. GROUP BY + LIMIT (top 5 cidades por linhas retornadas, sem ordenar por contagem — cuidado)
```

**5 exemplos avançados:**
```sql
SELECT categoria, subcategoria, SUM(preco) FROM produtos GROUP BY ROLLUP (categoria, subcategoria); -- 1. ROLLUP — subtotais + total geral automaticamente
SELECT categoria, subcategoria, SUM(preco) FROM produtos GROUP BY CUBE (categoria, subcategoria);      -- 2. CUBE — todas as combinações possíveis de subtotal
SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING COUNT(*) > 5;           -- 3. prévia de HAVING (11.4.3)
SELECT categoria, COUNT(*), SUM(preco) FROM produtos GROUP BY GROUPING SETS ((categoria), ());             -- 4. GROUPING SETS — combinações customizadas de agrupamento
SELECT date_trunc('month', data_pedido) AS mes, COUNT(*) FROM pedidos GROUP BY mes ORDER BY mes;              -- 5. agrupamento por mês truncado (comum em relatórios temporais)
```

#### 11.4.3 HAVING (filtro pós-agregação)

**[CONTEÚDO TEÓRICO]** `HAVING` filtra **grupos já formados**, depois do `GROUP BY` — diferente do `WHERE`, que filtra linhas individuais **antes** de qualquer agrupamento. A regra prática: se a condição usa uma função de agregação (`COUNT`, `SUM`, `AVG`...), ela vai no `HAVING`; se usa só colunas da tabela original, vai no `WHERE`. Tentar usar uma agregação no `WHERE` gera erro, porque naquele ponto do processamento o banco ainda não formou os grupos.

**[ANALOGIA]** Depois de separar a peneirada em pilhas por cidade (`GROUP BY`) e contar quantos itens tem cada pilha (`COUNT`), `HAVING` é o passo de "agora descarte as pilhas que têm menos de 10 itens" — um filtro que só faz sentido depois que as pilhas já existem, porque antes de agrupar não existe "quantidade da pilha" para comparar.

**5 exemplos básicos:**
```sql
SELECT cidade, COUNT(*) FROM clientes GROUP BY cidade HAVING COUNT(*) > 10;       -- 1. só cidades com mais de 10 clientes
SELECT categoria, SUM(preco) FROM produtos GROUP BY categoria HAVING SUM(preco) > 1000; -- 2. categorias com soma acima de um limite
SELECT departamento, AVG(salario) FROM funcionarios GROUP BY departamento HAVING AVG(salario) > 5000; -- 3. departamentos com média salarial alta
SELECT status, COUNT(*) FROM pedidos GROUP BY status HAVING COUNT(*) < 5;             -- 4. status raros (poucas ocorrências)
SELECT cidade, COUNT(*) FROM clientes GROUP BY cidade HAVING COUNT(*) = 1;               -- 5. cidades com exatamente 1 cliente
```

**5 exemplos intermediários:**
```sql
SELECT categoria, AVG(preco) FROM produtos WHERE estoque > 0 GROUP BY categoria HAVING AVG(preco) > 100; -- 1. WHERE (linha) + HAVING (grupo) na mesma consulta
SELECT cidade, COUNT(*) AS total FROM clientes GROUP BY cidade HAVING COUNT(*) > 5 ORDER BY total DESC;    -- 2. HAVING + ORDER BY pelo mesmo alias
SELECT departamento, COUNT(*), AVG(salario) FROM funcionarios GROUP BY departamento HAVING COUNT(*) > 3 AND AVG(salario) > 4000; -- 3. múltiplas condições no HAVING
SELECT categoria, MAX(preco) FROM produtos GROUP BY categoria HAVING MAX(preco) - MIN(preco) > 50; -- 4. HAVING com expressão combinando 2 agregações
SELECT cliente_id, COUNT(*) FROM pedidos GROUP BY cliente_id HAVING COUNT(*) > 1;              -- 5. clientes com mais de 1 pedido (clientes recorrentes)
```

**5 exemplos avançados:**
```sql
SELECT departamento, cargo, COUNT(*) FROM funcionarios GROUP BY departamento, cargo HAVING COUNT(*) > 2 ORDER BY departamento; -- 1. HAVING em agrupamento multi-coluna
SELECT categoria, SUM(preco) AS total, SUM(preco) / (SELECT SUM(preco) FROM produtos) AS participacao FROM produtos GROUP BY categoria HAVING SUM(preco) > (SELECT AVG(preco) * 100 FROM produtos); -- 2. HAVING com subquery escalar como referência
SELECT cliente_id, COUNT(*) AS pedidos, SUM(valor) AS total_gasto FROM pedidos GROUP BY cliente_id HAVING COUNT(*) >= 3 AND SUM(valor) > 5000; -- 3. HAVING combinando duas condições agregadas — perfil de "cliente VIP"
SELECT date_trunc('month', data_pedido) AS mes, COUNT(*) FROM pedidos GROUP BY mes HAVING COUNT(*) > (SELECT AVG(c) FROM (SELECT COUNT(*) AS c FROM pedidos GROUP BY date_trunc('month', data_pedido)) t); -- 4. meses acima da média mensal (HAVING + subquery sobre agregação)
SELECT categoria, COUNT(*) FILTER (WHERE preco > 100) AS caros FROM produtos GROUP BY categoria HAVING COUNT(*) FILTER (WHERE preco > 100) > 5; -- 5. HAVING sobre agregação condicional (FILTER, eco de 11.4.1.5)
```

---

### 11.5 Mini Projeto — Análise de Vendas de E-commerce (Kaggle)

**Dataset real usado:** [**Online Retail Dataset**](https://archive.ics.uci.edu/dataset/352/online+retail) (UCI Machine Learning Repository, também amplamente replicado no Kaggle como *"E-Commerce Data"* — [kaggle.com/datasets/carrie1/ecommerce-data](https://www.kaggle.com/datasets/carrie1/ecommerce-data)) — transações reais de um varejo online do Reino Unido entre 2010 e 2011, com colunas como `InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, `Country`. É um dos datasets mais usados no mundo para ensinar SQL/análise de dados justamente por combinar texto, data, quantidade e preço — dá pra aplicar todo o conteúdo desta aula em sequência.

**Passo a passo progressivo, usando exatamente os 4 tópicos desta aula, em ordem:**

```sql
-- Passo 1 (11.1): dar uma primeira olhada nos dados — SELECT básico
SELECT * FROM vendas LIMIT 20;

-- Passo 2 (11.1.2 + 11.1.3): reduzir às colunas relevantes, com nomes legíveis
SELECT invoiceno AS pedido, description AS produto, quantity AS quantidade,
       unitprice AS preco_unit, country AS pais
FROM vendas
LIMIT 20;

-- Passo 3 (11.2): filtrar só pedidos válidos (o dataset real tem devoluções com quantidade negativa)
SELECT invoiceno, description, quantity, unitprice, country
FROM vendas
WHERE quantity > 0 AND unitprice > 0;

-- Passo 4 (11.2.3): focar num país específico usando IN
SELECT invoiceno, description, quantity, unitprice
FROM vendas
WHERE quantity > 0
  AND country IN ('United Kingdom', 'Germany', 'France');

-- Passo 5 (11.3): ordenar pelas transações de maior valor, olhando só as 10 primeiras
SELECT invoiceno, description, quantity, unitprice, (quantity * unitprice) AS valor_total
FROM vendas
WHERE quantity > 0
ORDER BY valor_total DESC
LIMIT 10;

-- Passo 6 (11.4.1 + 11.4.2): agregação — faturamento total por país
SELECT country, SUM(quantity * unitprice) AS faturamento_total, COUNT(DISTINCT invoiceno) AS pedidos
FROM vendas
WHERE quantity > 0
GROUP BY country
ORDER BY faturamento_total DESC;

-- Passo 7 (11.4.3): HAVING — só países com faturamento relevante (evita ruído de países com 1-2 pedidos)
SELECT country, SUM(quantity * unitprice) AS faturamento_total, COUNT(DISTINCT invoiceno) AS pedidos
FROM vendas
WHERE quantity > 0
GROUP BY country
HAVING COUNT(DISTINCT invoiceno) >= 10
ORDER BY faturamento_total DESC
LIMIT 5;
```

Esses 7 passos usam, em sequência real e progressiva, todo o conteúdo de 11.1 a 11.4 — exatamente a estrutura pedida pelo Luiz: `SELECT` → `WHERE` → `ORDER BY`/`LIMIT` → `GROUP BY`/`HAVING`, aplicado sobre um dataset público de verdade, não um exemplo inventado.

---

### 11.6 Fluxograma e mapa mental — onde este conteúdo se encaixa

```mermaid
flowchart TD
    A["AULA 11 — Queries e Seleção de Dados"] --> B["11.1 SELECT básico"]
    B --> B1["11.1.1 SELECT *"]
    B --> B2["11.1.2 Colunas específicas"]
    B --> B3["11.1.3 Alias (AS)"]

    A --> C["11.2 WHERE — filtrando"]
    C --> C1["11.2.1 Comparação (=, >, <...)"]
    C --> C2["11.2.2 AND / OR / NOT"]
    C --> C3["11.2.3 BETWEEN, IN, LIKE, IS NULL"]

    A --> D["11.3 ORDER BY e LIMIT"]
    D --> D1["11.3.1 ORDER BY"]
    D --> D2["11.3.2 LIMIT / OFFSET"]

    A --> E["11.4 GROUP BY e agregação"]
    E --> E1["11.4.1 COUNT/SUM/AVG/MIN/MAX"]
    E --> E2["11.4.2 GROUP BY"]
    E --> E3["11.4.3 HAVING"]

    E --> F["11.5 Mini Projeto — Online Retail Dataset"]
    F --> G["Seção 12 — JOIN, CTE, subqueries"]
    G --> H["Seção 6 (pré-requisito) — PRIMARY/FOREIGN KEY"]

    style A fill:#4a5568,color:#fff
    style F fill:#2f855a,color:#fff
    style G fill:#2c5282,color:#fff
```

**Mapa mental do roadmap SQL (onde esta aula se encaixa no notebook inteiro):**

```
Fundamentos (Seções 1-3)          →  o que é dado/banco/SQL, modelagem ER
Estrutura (Seções 4-6)            →  database/schema/table, tipos, PK/FK
Escrita de dados (Seções 7-9)     →  INSERT/UPDATE/DELETE, DROP/TRUNCATE, ALTER
Ambiente (Seção 10)               →  setup local ou cloud
► LEITURA DE DADOS (Seção 11) ◄   →  SELECT → WHERE → ORDER BY/LIMIT → GROUP BY/HAVING  [VOCÊ ESTÁ AQUI]
Combinando tabelas (Seção 12)     →  JOIN, CTE, subqueries (dependem de tudo acima)
```

A Seção 11 é o **divisor de águas** do notebook: tudo antes dela é sobre criar/organizar a estrutura do banco; a partir dela (e na Seção 12, que a usa como pré-requisito direto) é sobre **extrair informação** dos dados já armazenados — que é, na prática, o que a maior parte do trabalho de análise de dados realmente é.

---

## 12. Consultas avançadas: JOIN, CTE e subqueries

*(exclusivo do Real-World SQL Projects — os outros 4 cursos não chegaram a essa profundidade; conteúdo aplicado sobre um dataset real de preços de jogadores de IPL/cricket, mas os padrões abaixo são genéricos. Pré-requisito: Seção 11 completa — esta seção assume que `SELECT`, `WHERE`, `GROUP BY` e `HAVING` já são familiares.)*

### 12.1 CASE WHEN: criar uma coluna categórica a partir de uma regra

```sql
SELECT
    jogador,
    preco,
    CASE
        WHEN preco > 15 THEN 'alto'
        WHEN preco BETWEEN 5 AND 15 THEN 'medio'
        ELSE 'baixo'
    END AS categoria_preco
FROM jogadores;
```

Combinado com `GROUP BY` em mais de uma coluna (ex: `GROUP BY time, categoria_preco`) e `COUNT(*)`, dá para responder "quantos jogadores em cada faixa de preço, por time" — o `GROUP BY` aceita múltiplas colunas, e cada combinação distinta vira uma linha do resultado.


### 12.2 UNION ALL: empilhar resultados de consultas diferentes numa tabela só

Útil para comparar dois subconjuntos lado a lado no mesmo resultado. Importante: sem uma coluna que identifique a origem de cada linha, o resultado combinado fica ambíguo — por isso é comum adicionar uma coluna com valor literal fixo antes de unir:

```sql
SELECT 'indiano' AS tipo_jogador, AVG(preco) AS preco_medio FROM jogadores WHERE tipo LIKE 'Indian%'
UNION ALL
SELECT 'estrangeiro', AVG(preco) FROM jogadores WHERE tipo LIKE 'Overseas%';
```


### 12.3 JOIN + CTE: combinar tabelas para responder perguntas que uma tabela só não responde

Uma **CTE** (Common Table Expression, cláusula `WITH`) cria uma tabela temporária nomeada, válida só durante a consulta — útil para quebrar um problema complexo em etapas nomeadas, em vez de aninhar subqueries ilegíveis. Padrão para "encontre a linha com o valor máximo de cada grupo" (mais robusto que só `ORDER BY` + `TOP 1`, que não lida bem com grupos):

```sql
WITH preco_maximo_por_time AS (
    SELECT time, MAX(preco) AS preco_max
    FROM jogadores
    GROUP BY time
)
SELECT j.time, j.jogador, j.preco
FROM jogadores AS j
JOIN preco_maximo_por_time AS pm
    ON j.time = pm.time
    AND j.preco = pm.preco_max;
```

O `JOIN` combina linhas de duas tabelas com base numa condição de igualdade (aqui, mesmo `time` **e** mesmo preço = o máximo daquele time) — é o mesmo mecanismo por trás da chave estrangeira (Seção 6), só que aplicado no momento da consulta, não da modelagem.


### 12.4 Subquery simples vs. subquery correlacionada

Uma **subquery simples** é resolvida uma única vez, de forma independente, e o resultado (normalmente um valor só) é usado no filtro da consulta externa:

```sql
SELECT jogador, preco
FROM jogadores
WHERE time = 'Chennai'
  AND preco > (SELECT AVG(preco) FROM jogadores WHERE time = 'Chennai');
```

Isso funciona para **um** time só, mas não escala — repetir manualmente para cada time seria inviável. A **subquery correlacionada** resolve isso: a subquery interna referencia uma coluna da consulta externa, então é reavaliada linha a linha:

```sql
SELECT p.jogador, p.preco, p.time
FROM jogadores AS p
WHERE p.preco > (
    SELECT AVG(preco) FROM jogadores WHERE time = p.time
);
```

Aqui, `p.time` (vindo da consulta externa) é usado dentro da subquery — para cada linha de `p`, o banco recalcula a média do time daquela linha especificamente, então a mesma consulta já responde para todos os times de uma vez, sem repetição manual.
