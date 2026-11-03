# Prioridade de Processamento

Campo separado da taxonomia — muda com o tempo, categoria não.
Define ordem de extração de ementas e de construção do currículo.

---

## Fila

| # | Cat | Nome | Vol. est. |
|---|-----|------|-----------|
| 1 | `16` | Desenvolvimento Pessoal & Produtividade | ~35 |
| 2 | `01` | Dados & Analytics | ~58 |
| 3 | `02` | IA / LLM / Agentes | ~78 |
| 4 | `08` | Ecommerce / Importação | ~41 |
| 5 | `05` `03` `04` `06` | **Faixa TI/CS** | ~150 |
| 6 | `09` | Marketing Digital | ~200 |
| 7 | `13` | Produção de Mídia & Ferramentas | ~65 |
| 8 | `11` | Empreendedorismo / Gestão | ~70 |
| 9 | `10` | Vendas & Negociação | ~40 |
| 10 | `12` | Finanças & Investimentos | ~65 |
| 11 | `14` `15` `17` `18` `19` `20` | **Bloco Pessoal** | ~180 |
| — | `99` | Descarte | ~35 |

---

## Ordem interna

### Faixa 5 — TI/CS
Por camada de decaimento (princípio primeiro, ferramenta por último):

`05` CS Fundamentos → `03` Eng. Software → `04` DevOps/Cloud → `06` Segurança

### Categoria `01` — Dados
Estatística primeiro: é pré-requisito de ML/DL e é camada princípio (não deprecia).

`estatistica` → `ingestao_extracao` → `higienizacao` → `etl_elt` → `modelagem` →
`arquitetura_dados` → `engenharia_dados` → `analise_bi` → `ciencia_dados` → `ml` → `deep_learning`

### Categoria `02` — IA
`fundamentos_llm` → `prompt` → `rag` → `agentes_orquestracao` → `avaliacao` →
`fine_tuning` → `produtizacao_aiops`

### Bloco Pessoal (11)
Sem ordem interna definida — indexação leve, consulta sob demanda.
`14` Carreira · `15` Idiomas · `17` Saúde · `18` Comportamento · `19` Hobbies · `20` Espiritualidade

---

## Nível de tratamento por faixa

Nem toda categoria merece o pipeline completo.

| Faixa | Tratamento |
|-------|-----------|
| 1–5 | Completo: ementa → currículo consolidado → documentação-artigo |
| 6–10 | Ementa + currículo. Documentação só sob demanda. |
| 11 | Indexação leve: o que existe, onde está, qual a ementa. |
| 99 | Nada. |

---

## Justificativa da posição 1

`16` Desenvolvimento Pessoal & Produtividade contém autodidatismo, método de estudo
e organização — o meta-nível do projeto inteiro. Num horizonte de anos consumindo
500+ cursos, método de estudo é multiplicador de tudo que vem depois; aprendê-lo no
fim significa ter estudado errado o caminho todo.

Custo baixo: ~35 canais, a menor fila da lista. Atrasa `01` Dados em pouco.

Mesma lógica de camada que colocou estatística antes de ML e CS Fundamentos antes
de DevOps — o que não deprecia e sustenta o resto vem primeiro.

**Movível.** Se preferir Dados na frente, é só trocar 1↔2.

---

## Atualização 2026-08-25 — Reestruturação por AREA > SUBAREA > CURSO + pipeline de transcrição

### Regra de transcrição — vídeo de saudação não conta
Vídeo de abertura/boas-vindas sem conteúdo técnico **não é transcrito nem entra no unificado**.
"Módulo 1" de um curso, para efeito de unificação, é o primeiro vídeo que ensina algo de fato.
Confirmado na prática: os 7 canais do grupo `claude_especifico` tiveram vídeo 1 = saudação pura
(zero conteúdo) — inclusive **Claudepro-Rafavoss** e **ClaudePRO-RafaVoss** com o texto de boas-vindas
idêntico palavra por palavra, confirmando que são o mesmo curso duplicado em 2 canais.

### Fluxo de transcrição (redefinido 2026-08-27 — ver `docs/WORKFLOW_UNIFICACAO.md` e `docs/ARQUITETURA_PIPELINE.md` para a versão completa)
O objetivo final é **um único notebook por subárea**, não um notebook por módulo/curso:
1. Transcrever (Whisper, matéria-prima) todos os vídeos com conteúdo real de todos os cursos
   priorizados da subárea — um arquivo por vídeo, curso por curso, sem comparar nada ainda.
2. Ler o conteúdo bruto de **todos** os cursos da subárea de uma vez e escrever uma síntese
   deduplicada: onde 2+ cursos explicam o mesmo conceito, fundir numa explicação só
   (combinando os ângulos complementares, nunca só "escolher a melhor versão e descartar o
   resto"); onde um curso traz algo exclusivo, preservar integralmente. Isso é trabalho de
   leitura/reescrita real, não um script — resultado em
   `TRANSCRICOES/<AREA>/UNIFICADO/SINTESE_<subarea>.md`.
3. Gerar o notebook único da subárea a partir dessa síntese
   (`FORMACOES/rebuild_area_notebook.py`).
4. Vinicius estuda o notebook unificado da subárea.
5. Só depois da confirmação de estudo, libera transcrição de mais cursos/subárea seguinte.

*(Modelo anterior a 2026-08-27, obsoleto: transcrever módulo a módulo em lockstep entre
cursos e gerar um `.ipynb` por módulo. Substituído porque o produto real que importa é a
síntese completa por subárea, não fatias por módulo numeradas de forma frágil entre cursos
desalinhados.)*

### Reclassificação — separar "ferramenta pura" de "ferramenta aplicada a um nicho"
Erro identificado: `estatistica` tratava como equivalentes 3 cursos que na verdade são:
- **Estatística pura** (ferramenta/técnica, não deprecia, serve de base para tudo) → subárea `estatistica_pura`
- **Estatística aplicada a um nicho específico** (perícia judicial) → não é estatística geral, é conteúdo de nicho

Regra geral daqui pra frente: sempre que um curso for "ferramenta X aplicada à área Y" (estatística
para perícia judicial, ciência de dados para bioquímica, análise de dados para mercado financeiro,
Excel para mercado financeiro etc.), ele vai para uma subárea `conteudo` com marcação de nicho
(`conteudo:pericia_judicial`, `conteudo:mercado_financeiro`, `conteudo:macroeconomia`...). Isso não é
prioridade de estudo agora, mas fica mapeado — no futuro, quando Vinicius for criar conteúdo pra
nichos fora de TI/Dados, esses cursos viram matéria-prima pronta.

Também separado dentro de Dados: **linguagem de programação** (mecânica da linguagem: SQL, Python
puro) é diferente de **análise de dados** (EDA, importação, higienização — técnica que se aplica
usando SQL/Python/Excel como ferramenta). Um curso "Python para Análise de Dados" pertence à
subárea `analise_dados`, não a `linguagem_programacao` — o foco é a técnica de análise, não a sintaxe.

### Ordem de prioridade real (substitui a lista antiga de categorias 01-20 no que toca Dados/IA)

1. **LLM / IA** — ganho imediato no trabalho atual (é onde Vinicius atua hoje)
2. **Análise de Dados + Linguagens de Programação (SQL/Python)** — pré-requisito pra começar a criar
   conteúdo de dados: primeiro ensina a linguagem, depois a técnica de análise
3. **Data Science** — depois de dominar análise ponta a ponta, intensifica com técnicas mais avançadas
4. **Data Engineering + Conteúdos de nicho** — bagagem extra, não prioritário; roda em paralelo
   (enquanto estuda engenharia, já aplica análise/DS em nichos variados de TI/Dados pra atrair audiência)
5. **Computação** — conquista pessoal (formação em Ciência da Computação nunca exercida), só quando
   já houver maturidade e volume de conteúdo de Dados/IA consolidado. Baixa prioridade deliberada.

### Pendências de transcrição mapeadas para o futuro (não apagar do radar)
- `Do Zero ao Whatsapp - Integração com ChatGPT` — reclassificado para `conteudo:produtividade_ia` (não ensina LLM, ensina integração de API/produto — vale como marketing/uso, não como técnica de IA)
- `Intro to LLM Security - OWASP Top 10 for LLM` — mantém como único técnico real do lote `llm_fundamentos`
- `PyTorch for Deep Learning Bootcamp` (351 vídeos) — indexado, retomar quando Data Science/Deep Learning amadurecer

### Separação Claude x LLM técnico
`claude_especifico` (7 canais) é um grupo próprio, separado de `llm_fundamentos` — mas **sem reclassificar
como "conteúdo de uso"**: os 7 cursos seguem sendo unificados normalmente entre si (mesmo assunto,
sem essa preocupação de pureza técnica que se aplica ao grupo LLM/Whatsapp).

### O'Reilly real (livros completos, não relatórios) — github.com/DanielRizvi/oreilly-books-collection-
⚠️ Repositório de e-books piratas da O'Reilly (copyright violado) — usar com consciência, não automatizar
download em massa. Só 16 livros completos, cobertura concentrada em Ciência de Dados/IA:

| Livro | Área |
|---|---|
| Hands-On Large Language Models ⭐ | LLM/IA (técnico real) |
| AI Engineering ⭐ | LLM/IA (técnico real) |
| NLP with Transformer Models | LLM/IA |
| Generative Deep Learning | Deep Learning |
| Reinforcement Learning Industrial Applications | Ciência de Dados |
| Building ML-Powered Applications | Ciência de Dados |
| Practical ML for Computer Vision | Ciência de Dados |
| Low-Code AI | Ciência de Dados |
| Practical MLOps | Ciência de Dados |
| Explainable AI for Practitioners | Ciência de Dados |
| Mastering API Architecture | Computação |
| Communication Patterns (DevRel) | Computação |
| 3D Data Science, Deep Learning for Life Sciences, IoT x2 | Fora de escopo/nicho |

Sem cobertura: **Linguagens (Python/SQL), Análise de Dados, Engenharia de Dados, Cloud** — esqueleto
desses continua vindo só dos relatórios O'Reilly gratuitos (rasos) + cursos transcritos.

### Estrutura de diretórios das transcrições (versionada no repo)

```
TRANSCRICOES/
  LLM_IA/
    CURSO_01_Claude_Academy/ ... CURSO_06_Master_Class/  (materia-prima, 1 arquivo por video)
    UNIFICADO/
      modulo_02.md, modulo_03.md    (concatenacao bruta — so referencia, nao e o produto final)
  LINGUAGENS/
    CURSO_02_SQL_Impressionador_Hashtag/ ... CURSO_05_Master_Modern_SQL/  (materia-prima)
    UNIFICADO/
      SINTESE_SQL.md                (produto: sintese deduplicada dos 4 cursos de SQL)
  ANALISE_DADOS/
    CURSO_01_Introducao_Estatistica_Aplicada/ ... CURSO_08_Preditiva_Analytics/  (materia-prima)
    UNIFICADO/
      SINTESE_PYTHON_DADOS.md       (produto: sintese Matplotlib/Seaborn + Pandas)
  ESTATISTICA/ CIENCIA_DADOS/ ENGENHARIA_DADOS/ COMPUTACAO/
    UNIFICADO/            (pendente — aguardando lote de cursos + sintese)
```

Notebook final gerado a partir de cada `SINTESE_*.md` via `FORMACOES/rebuild_area_notebook.py`
fica em `FORMACOES/<NN_AREA>/<AREA>_unificado.ipynb` — um único arquivo por subárea.

Migrado de `PESSOAL/TRANSCRICAO/` (fora do repo) para `TRANSCRICOES/` dentro deste repo em
2026-08-25, por pedido explícito — as transcrições passam a ser versionadas no GitHub junto
com o código do pipeline.

## Atualização 2026-08-26 — Split de `analise_dados_e_linguagens` em 3 áreas independentes

Pedido explícito do Luiz: a área `analise_dados_e_linguagens` (que já agrupava
`estatistica_pura`, `linguagem_programacao_sql`, `analise_dados` e
`analise_dados_conteudo_mercado_financeiro` como subáreas de uma coisa só) virou 3 áreas
top-level independentes em `SCRIPTS/config/areas.yaml`:

- **`estatistica`** ← ex-subárea `estatistica_pura`
- **`linguagens`** ← ex-subárea `linguagem_programacao_sql`
- **`analise_dados`** ← ex-subáreas `analise_dados` + `analise_dados_conteudo_mercado_financeiro`

A ordem de prioridade real (estatística → linguagem → análise) não muda — só deixou de estar
implícita dentro de uma área guarda-chuva e passou a ser explícita em `prioridade_areas`.

Nova ordem completa: **1 LLM/IA → 2 Estatística → 3 Linguagens → 4 Análise de Dados →
5 Ciência de Dados → 6 Engenharia de Dados (ex-`engenharia_dados_e_conteudo`, renomeada) →
7 Computação**.

Adicionada também a área **`cloud`** (top-level, ainda sem canais mapeados no corpus —
placeholder aguardando mapeamento; prioridade não definida, perguntar ao Luiz quando houver
conteúdo pra classificar ali).

## Atualização 2026-09-01 — Split de `llm_ia` em `claude` + `llm_ia` redefinida

Pedido explícito do Luiz: a área `llm_ia` original misturava uso prático da ferramenta Claude
(subárea `claude_especifico`) com engenharia de IA de verdade (`llm_fundamentos`,
`deep_learning`). Critério do Luiz: **`llm_ia` só deve valer para Engenharia de IA/Engenharia
de ML/DL/IAOps/MLOps/Agent Engineering** — uso da ferramenta Claude entra em área própria.

- **`claude`** (nova, top-level, prioridade 1) ← ex-subárea `claude_especifico`: os 6 canais
  de uso prático do Claude (Claudepro-Rafavoss, Mestre do Claude, Claude Academy, Claude
  Impressionador, Elite da IA-Claude, Claude Master Class). Diretório `TRANSCRICOES/CLAUDE/`
  (ex-`TRANSCRICOES/LLM_IA/`, mesmos CURSO_01-06 e UNIFICADO). Mantém a prioridade 1 (ganho
  imediato no trabalho) que a antiga `llm_ia` tinha.
- **`llm_ia`** (redefinida, top-level, prioridade 8 — última da fila) ← ex-subáreas
  `llm_fundamentos` (Intro to LLM Security, não mapeado) + `deep_learning` (PyTorch Deep
  Learning Bootcamp, só indexado). Diretório `TRANSCRICOES/LLM_IA/` recriado do zero só com
  `CURSO_01_PyTorch_Deep_Learning_Bootcamp` (renumerado de CURSO_07). Deprioritada porque hoje
  não tem conteúdo real transcrito — só entra quando houver engenharia de IA/ML/DL/IAOps/
  MLOps/Agent Engineering de fato mapeada.

## Atualização 2026-09-01 — Linguagens: separar por linguagem, sequência Excel→SQL→Python, expansão SQL/Python

Pedido explícito do Luiz, com contexto do canal dele: a sequência pedagógica do conteúdo
inicial é **1) Excel → 2) SQL (usando Excel de suporte) → 3) Python (usando Excel+SQL de
suporte)**. Regras fixadas em `areas.yaml` (campo `ordem_pedagogica_canal` e `ordem` por
subárea):

- **Sintetizar separado, não misturado**: cada linguagem tem sua própria síntese
  (`SINTESE_EXCEL.md`, `SINTESE_SQL.md` já existe, `SINTESE_PYTHON.md` nova) antes de qualquer
  notebook único de Linguagens juntar tudo. Ver `regra_unificacao` no `areas.yaml`.
- Subárea `linguagem_programacao_sql` renomeada para `sql` (ordem 2). `excel` vira ordem 1
  (ids dos 4 canais adicionados). Nova subárea `python` (ordem 3, 5 canais confirmados).
- **Varredura no corpus classificado (921 canais)** por SQL/Python: nenhum SQL novo (os 7 já
  mapeados cobrem tudo — 5 já transcritos, faltavam 2: Power BI Bootcamp e Query GA4/BigQuery).
  5 candidatos de Python genuínos confirmados pelo Luiz: Python 3 Básico ao Avançado-Luiz
  Otávio Miranda, Python Fundamentos-Bruce Fonseca, Python Office-Automações, 100 Days of
  Code Python Pro Bootcamp, Aprendendo Python Intermediário-ASIMOV. 3 candidatos niche
  descartados por ora (Debugging Python, Bioinformática Python, Programação Concorrente/
  Async Python) — ficam registrados em `candidatos_niche_nao_incluidos` no areas.yaml.
- Script novo `32_linguagens_expansao_python_sql.py`: transcreve **só o módulo 1** (1 vídeo
  real, `max_reais=1`) dos 7 cursos pendentes (2 SQL + 5 Python) — segue a regra "módulo por
  módulo" à risca, diferente dos scripts 30/31 que usaram `max_reais=10` por decisão pontual.
  Atenção: Power BI Bootcamp precisa revisão manual se o vídeo 0 cair em conteúdo de Power BI
  em vez de SQL (regra `scopo_visualizacao`).
- **Go adicionado por pedido do Luiz** para depois de finalizar SQL/Python (nova subárea `go`,
  ordem 4) — não é da trilha Excel/SQL/Python do canal, mas ele quer mapear. Duplicata
  suspeita entre os 2 canais Go encontrados, checar antes de transcrever.
- **Kotlin, C#, Lógica de Programação genérica** → subárea `outras_linguagens` (ordem 5),
  prioridade baixa fixada pelo Luiz: "não é comum em área de dados".
- Fila de execução: como o script usa a mesma sessão Telethon (`bit42_mod1`) do job de
  ANALISE_DADOS (CURSO_13) que já estava rodando, não dá pra rodar em paralelo — configurado
  um watcher (PowerShell, processo destacado) que espera o job atual terminar e dispara o
  script 32 automaticamente. Outro watcher separado mata qualquer transcrição ativa às 8h de
  02/09/2026, conforme pedido do Luiz ("só pare a transcrição às 8h da manhã").

Nova ordem completa: **1 Claude → 2 IA_Maths → 3 Linguagens → 4 Análise de Dados →
5 Ciência de Dados → 6 Engenharia de Dados → 7 Computação → 8 LLM/IA (engenharia)**.

Script `28_claude_modulos_2_3.py` atualizado (`SAIDA` de `TRANSCRICOES/LLM_IA` para
`TRANSCRICOES/CLAUDE`). `oreilly_livros_completos.llm_ia` no `areas.yaml` não mudou de nome —
os livros lá (Hands-On LLMs, AI Engineering, NLP w/ Transformers, Generative DL) já eram
conteúdo de engenharia, então continuam corretos sob a `llm_ia` redefinida.

## Atualização 2026-09-02 — Incidente CURSO_13 (queda overnight) + healthcheck de conexão

Na madrugada de 2026-09-01→02, o job de transcrição do CURSO_13 (Excel-Karine Lagos) ficou
~26h rodando sem produzir nenhum vídeo novo. Log mostrou erros repetidos de conexão MTProto
(`WinError 1236`, `wrong session ID`, `TimeoutError` ao reconectar) — sintoma típico de queda
de rede local (ex: laptop suspenso/hibernado) que interrompe a sessão Telethon no meio e força
reconexões que nem sempre se recuperam sozinhas. O watcher que devia parar a transcrição às 8h
(criado em 2026-09-01) também não disparou a tempo — a hipótese é que `Start-Sleep` fica
pausado durante hibernação/suspensão da máquina, então o tempo "dormido" não conta para o
timer. Processo foi morto manualmente às 09:04 (`taskkill /F`).

**Achado importante:** matar o processo à força deixou o arquivo `sessions/bit42_mod1.session`
com um `.session-journal` órfão, causando `sqlite3.OperationalError: database is locked` em
qualquer tentativa de abrir a MESMA sessão Telethon logo em seguida. Isso é esperado com
SQLite (uma escrita não commitada) e normalmente se resolve sozinho assim que nenhum processo
mais segura o arquivo — não é um problema do canal/curso específico. Confirmado rodando o
script de expansão de Linguagens (32) logo depois: funcionou normalmente, produzindo o módulo
1 de `CURSO_07_SQL_PowerBI_Bootcamp` em minutos.

**Healthcheck de conexão criado:** `src/utils/33_telegram_healthcheck.py`, rodando a cada hora
via watcher PowerShell destacado (processo independente da sessão do Claude/terminal). Testa,
SEM usar a sessão Telethon (pra não competir com transcribe/ ativo e não repetir o erro de
"wrong session ID" por conexão duplicada):
1. Alcançabilidade TCP pura aos 4 data centers públicos do Telegram (DC1/DC2/DC4/DC5)
2. Alcançabilidade genérica de internet (Cloudflare/Google DNS) — distingue "sem internet" de
   "só Telegram inacessível"
3. Liveness do pipeline: processo `python.exe` vivo + há quanto tempo o `.md` mais recente em
   `TRANSCRICOES/` foi criado. Processo vivo + >90min sem arquivo novo → `status=PIPELINE_TRAVADO`
   (foi exatamente o padrão do incidente do CURSO_13).
Log: `SCRIPTS/scratch/logs/telegram_healthcheck.log` (append, 1 linha por execução, formato
`[timestamp] status=... telegram_dcs_ok=N/4 (...) internet_ok=N/2 processo_transcribe_vivo=...
ultimo_arquivo=... ha Xmin`). Testado manualmente em 2026-09-02 09:15 com resultado `OK`
(4/4 DCs, processo vivo, último arquivo há 6min).

Limitação conhecida: assim como o watcher de stop das 8h, esse loop também usa `Start-Sleep`
num processo PowerShell destacado — sujeito à mesma limitação de pausar durante hibernação da
máquina. Não resolve esse problema de raiz, só dá visibilidade melhor quando a máquina está
ligada.

## Realinhamento 2026-09-02 — Top 10 eliminado, unidade = subárea × módulo, .ipynb vira documento vivo

Pedido explícito do Luiz. Três mudanças estruturais no CONTRATO de trabalho, mais a Fase 0 de
mapeamento executada na mesma sessão.

### (a) O "Top 10" morreu

O lote de 10 cursos era fronteira arbitrária criada para conveniência do Claude. O Luiz apontou
o efeito real: "o Top 10 foi para exclusivamente facilitar sua vida" — e o custo era duplo.
Forçava um round-trip humano ("me pede o próximo top 10") por zero ganho de qualidade, e
impedia a avaliação de duplicidade/qualidade, porque não se decide que dois cursos são o mesmo
sem conhecer o conjunto inteiro da subárea.

Substituído por: **unidade de trabalho = SUBÁREA × MÓDULO**. Todos os cursos ativos da subárea,
no módulo N, sem cap. O único corte legítimo é o registrado em `areas.yaml` como `descartados`
com motivo — nunca um lote de conveniência.

### (b) A grade de tópicos vem das ementas, não das transcrições

Etapa nova (4.5 no io_schema), roda antes de qualquer Whisper. Os scripts `05_indice_canal.py`
e `16_escanear_ementa_dados.py` já leem os títulos dos vídeos de um canal sem baixar nem
transcrever. Com a subárea fechada: extrair a ementa de todos os cursos → avaliar duplicidade e
qualidade → montar o esqueleto TÓPICO/SUBTÓPICO unificado → só então transcrever, preenchendo
slots já definidos.

Motivo: unificar 12 transcrições em prosa corrida é leitura de volume alto com risco alto de
perder subtópico — o próprio caso que o Luiz usou de exemplo (curso 1 tem todas as tipagens mas
não tem BREAK/CONTINUE; curso 2 tem BREAK/CONTINUE mas não tem FLOAT). Com a grade montada a
partir das ementas, essa diferença é visível antes de transcrever, não é algo a descobrir lendo.

Inclui um passo de **gap pedagógico**: revisar a grade procurando salto de sequência (o exemplo
dele foi TIPAGEM > ESTRUTURA DE REPETIÇÃO > PARALELISMO, faltando o meio) e inserir o subtópico
que falta. Autorização explícita do Luiz para o Claude acrescentar conteúdo que nenhum curso
cobriu.

### (c) O .ipynb é documento vivo — e por isso procedência passou a ser obrigatória

O Luiz explicitou que a etapa de unificação "estará sempre em manutenção": ele lê artigos e
repositórios continuamente e vai pedir acréscimo ao longo do tempo. Além disso, depois da
transcrição completa de uma subárea ele manda uma lista de repos GitHub que põem os aprendizados
em prática, para o Claude complementar o notebook com os códigos práticos — e se algo está no
repo e não está no unificado, escrever a explicação a partir da documentação oficial da
ferramenta/lib/stack.

Isso significa que o notebook passa a receber conteúdo de **5 origens**: curso transcrito, repo
GitHub, artigo, doc oficial e gap-fill do Claude. Consequência: sem rastro, em 3 meses ninguém
sabe se uma explicação veio de um curso transcrito ou foi escrita pelo Claude. E como esse
material vira conteúdo do canal do Luiz, conteúdo do Claude passando por "conteúdo de curso" é
risco real.

Contrato adotado (aprovado pelo Luiz, que pediu explicitamente "coloque o fill e a origem da
informação"): **todo subtópico carrega procedência logo abaixo do título**, por subtópico e não
resumida no fim do arquivo — porque a manutenção é por subtópico.

```
### 2.2 — WHILE / BREAK / CONTINUE
> fontes: CURSO_09 · CURSO_12 · CURSO_13
> exemplos: CURSO_09 (contador), CURSO_12 (validação de input)
> ⚠️ gap-fill: seção `else` do while — não estava em nenhum curso
>   origem: docs.python.org — https://docs.python.org/3/reference/compound_stmts.html#the-while-statement
```

Regras que vão junto:

- **Marcador E origem, sempre juntos.** "gap-fill" sozinho não serve: sem dizer de onde veio, o
  Luiz não consegue validar. A origem tem que ser verificável — URL exata da seção da doc,
  título+capítulo de livro, ou owner/repo+caminho de arquivo.
- **Proibido escrever de memória.** Se não houver fonte citável, o subtópico fica TODO e entra
  na lista de perguntas ao Luiz. Não inventar.
- **Ciclo de validação:** Claude escreve marcado → Luiz lê e valida → remove o ⚠️. A linha
  `origem` permanece, vira fonte permanente do subtópico.
- **Exemplos nunca se perdem:** quando 2+ cursos explicam o mesmo conceito com exemplos
  aplicados diferentes, a explicação é uma só (fundida) mas todos os exemplos são preservados,
  cada um creditado. Nunca escolher "o melhor e descartar o resto".
- **Inserção não reescreve:** acréscimo entra no subtópico certo e mantém a numeração estável
  (N.M) para o Luiz não perder a referência do que já estudou. Subtópico novo no meio usa sufixo
  (2.2a) em vez de renumerar tudo.

### Reforço de estratégia (2026-10-06) — doc/repo como fonte PRIMÁRIA, não só gap-fill

Pedido explícito do Luiz: quando documentação oficial ou repositório GitHub já cobre um conceito
com qualidade, **essa é a fonte preferida** — não é preciso esperar o curso transcrito pra
escrever o subtópico, e não vale manter uma explicação fraca só porque "veio de curso" quando a
doc cobre melhor o mesmo ponto. Baixar/transcrever vídeo fraco deixa de ser passo obrigatório
quando a doc/repo já resolve o conceito com qualidade igual ou superior.

Isso **não desvaloriza** o conteúdo do curso: quando o curso tem algo que a doc não tem — um
exemplo prático aplicado a um contexto específico (ex.: um caso de uso num contexto legal, um
cenário de negócio real) — esse material é insubstituível e entra do mesmo jeito, combinando as
duas fontes no mesmo subtópico (teoria pela doc/repo + exemplo prático do curso). Regra geral:
**nunca perder conteúdo bom pela dificuldade de combinar fontes** — priorizar ser funcional e
prático na montagem do subtópico, mesmo que isso signifique mesclar doc oficial e transcrição no
mesmo bloco de texto, em vez de descartar um lado por complexidade de integração.

Isso não substitui o contrato de procedência da seção acima — toda fonte continua precisando ser
citada, gap-fill continua exigindo origem verificável. Só reordena a prioridade entre fontes
quando mais de uma está disponível para o mesmo subtópico: **doc/repo primeiro, curso sempre que
tiver algo exclusivo (prático/contextual) que a doc não cobre.**

### Triagem doc-vs-transcrição — PASSO OBRIGATÓRIO antes de todo run (2026-10-07)

Operacionaliza a regra acima. **Toda transcrição, de qualquer subárea, passa por esta triagem
antes de disparar o run** — pedido explícito do Luiz em 2026-10-07, depois que a triagem de SQL
cortou 67 de 146 vídeos (~14h de CPU) sem perder conteúdo.

**Quando fazer:** logo depois de `35_mapa_modulos.py` gerar o `MAPA_MODULOS_<subarea>.yaml`,
antes de qualquer Whisper. É leitura de títulos, custo zero.

**Como classificar cada módulo do mapa:**

| Classificação | Critério | Destino |
|---|---|---|
| **DOC** | teoria canônica, padronizada, coberta por livro-texto reconhecido ou doc oficial; conceito não muda por SGBD/versão | escrever na síntese a partir da doc, com `origem:` verificável. **Não transcrever.** |
| **TRANSCREVER** | exemplo aplicado em contexto específico (negócio, jurídico, dataset real); walkthrough de ferramenta onde a ferramenta importa; raciocínio de trade-off do instrutor; sintaxe demonstrada rodando | transcrever normalmente |
| **MISTO** | módulo com os dois tipos | transcrever só os vídeos de exemplo; teoria vai pra doc |

**Regra de segurança:** na dúvida entre DOC e TRANSCREVER, transcreve. O custo de transcrever
algo que a doc cobria é tempo; o custo de cortar um exemplo exclusivo é perda permanente de
conteúdo — assimetria que justifica o viés.

**Como executar o corte:** `36_transcrever_modulos.py` aceita `--pular-modulos 12` ou
`--modulos 7,8,9` (mutuamente exclusivos). A semântica de `--pular-modulos` é conservadora:
só pula o vídeo se **todos** os módulos dele estiverem na lista — vídeo que alimenta o módulo
cortado **e** um módulo ativo continua sendo transcrito.

**Registrar sempre:** qual módulo virou DOC e por quê, para a etapa de síntese saber que aquele
conteúdo precisa ser escrito a partir de fonte citável (e não assumir que "faltou transcrever").

#### Decisão SQL (2026-10-07): módulo 12 → DOC

Módulo 12 (Modelagem: MER, mapeamento relacional, dependência funcional, normalização
1FN/2FN/3FN/BCNF, álgebra relacional) — 67 vídeos, 100% do curso IFPB — **não será transcrito
por inteiro**. Transcritos antes do corte e mantidos: `msg0010`–`msg0037` (inclui os exemplos
práticos `Exemplo1`, `Exemplo2`, `Dicionário de Dados`, `Refinamento - Exemplo 1`, que são
exercícios guiados de modelagem no brModelo — conteúdo aplicado, não teoria).

Justificativa do corte dos 39 restantes: é o conteúdo **mais padronizado que existe** em banco
de dados, e o próprio curso do IFPB segue Elmasri & Navathe (*Fundamentals of Database Systems*)
— a doc não só substitui, é **superior**, porque a transcrição corrompe os termos técnicos
(ver seção de qualidade de transcrição abaixo). Os ~10 que não eram teoria pura eram repetição
do mesmo padrão de exercício já capturado.

Fonte a usar na síntese do módulo 12: Elmasri & Navathe (capítulos de modelagem ER,
mapeamento ER→relacional, dependência funcional e normalização) + documentação oficial do
PostgreSQL/MySQL onde houver sintaxe envolvida.

### Qualidade da transcrição — `language` e `initial_prompt` (2026-10-07)

Achado ao auditar o conteúdo real de `msg0017_exemplo1.md`: o Whisper estava corrompendo
sistematicamente todo termo técnico, porque o script chamava `model.transcribe()` **sem
`language` e sem `initial_prompt`**. Casos reais medidos:

| Dito | Transcrito |
|---|---|
| brModelo | "BR mode", "bermodeiro" |
| ator | "a torre", "aturo" |
| auto-relacionamento | "alto relacionamento" |
| gêneros | "châneros", "jêneros" |
| triângulo amoroso | "triago amoroso" |

#### ⚠️ Correção no mesmo dia — idioma é POR CURSO, nunca global

A primeira versão desta correção fixou `language="pt"` **global**, assumindo que o corpus todo
era PT-BR. **Estava errado e saiu caro:** metade dos cursos de SQL é em inglês (M, RW, E, B,
GA4). Forçar `pt` sobre áudio em inglês produz transcrição **muito pior** do que não passar
idioma nenhum — o decoder entra em loop (`"o que é do que é do que é..."` repetindo por
parágrafos) e inventa palavras (`expenditure`→"expandimento", `expensive`→"prisionecer").

10 arquivos (7 do curso M, 3 do RW) tiveram que ser apagados e refeitos. Os 14 do IFPB
(português) do mesmo run ficaram corretos e foram preservados.

Implementação final em `36_transcrever_modulos.py`:
- **`IDIOMA_CURSO`** — dict sigla→idioma. **Curso ausente do dict cai em `None` = autodetecção
  do Whisper**, que é o comportamento original e seguro. Só declarar o idioma de um curso
  depois de **conferir o áudio/transcrição dele**.
- **`PROMPT_DOMINIO` indexado por `(subárea, idioma)`** — o prompt tem que estar no **mesmo
  idioma do áudio**, senão cai na mesma armadilha e puxa o decoder pro idioma errado.
  `PROMPT_DEFAULT` cobre subárea sem vocabulário próprio cadastrado.
- Helper `config_audio(subarea, curso)` devolve `(idioma, prompt)` casados.

**Ambos têm custo zero de tempo de processamento.** Ao abrir subárea ou curso novo: conferir o
idioma do áudio primeiro, só então cadastrar em `IDIOMA_CURSO` e `PROMPT_DOMINIO`. Na dúvida,
deixar fora do dict — autodetecção erra menos que idioma forçado errado.

**Lição geral:** validar a premissa ("o corpus é todo PT") antes de aplicar otimização global.
Teria sido pego em 1 minuto abrindo um arquivo de cada curso antes de rodar.

**Decisão em aberto (não implementada):** subir `MODELO_WHISPER` de `base` para `small` melhora
bastante PT técnico, mas custa ~2x o tempo por vídeo. Não foi feito — depende de decisão do Luiz
sobre o trade-off tempo×qualidade, dado o prazo de 30/10.

### Fase 0 — mapeamento total dos canais técnicos (executada 2026-09-02)

Motivo de existir: a pergunta do Luiz era "continuo pedindo top 10, ou mapeio tudo primeiro?".
O dado decidiu. `areas.yaml` mapeava **72 IDs**, mas o corpus tem **207 canais técnicos**
(categorias 01-06 da taxonomia) — **137 nunca foram triados em subárea**.

O argumento decisivo é de invalidação, não de eficiência: havia módulo 1 de 5 cursos de Python
transcrito, e 44 canais não mapeados na cat 03 (Eng. Software) que podiam conter mais Python. Se
a unificação fosse feita com 5 e aparecessem mais 6 depois, o merge estaria inválido — não se
"soma" um curso novo num merge já feito sem reler tudo, e é exatamente aí que subtópico se
perde. Avaliar duplicidade também é impossível sem a lista fechada.

E mapear é barato: classificação por nome + amostra de mensagens, zero Whisper, zero download de
vídeo. O caro é transcrever. Por isso: **mapeamento global e exaustivo uma vez; transcrição
continua por subárea, na ordem de prioridade** (a transcrição é o gargalo real — sessão Telethon
única, sem paralelismo, e o incidente de 26h travado do CURSO_13 provou a fragilidade).

Distribuição dos 137 e o que a triagem produziu:

| Cat | Bloco | Não mapeados | Destino |
|---|---|---|---|
| 01 | Dados & Analytics | 4 | quase completo — só `#n5 Preditiva` (o CURSO_14 já planejado, nunca registrado no yaml) + 3 descartes |
| 02 | IA / LLM / Agentes | 47 | 11 para `llm_ia` (subáreas novas), 9 para `agentes_nocode`, **24 descartados** |
| 03 | Eng. Software | 44 | 5 Go novos + 1 Python + 11 `outras_linguagens`; 22 para a área nova `engenharia_software`; 5 agregadores descartados |
| 04 | DevOps / Cloud / Infra | 29 | povoou a área `cloud`, que era placeholder vazio |
| 05 | CS Fundamentos | 5 | `computacao` (era 0 canais), 1 para `ia_maths`, 1 descartado |
| 06 | Segurança | 8 | 2 roteados para fora (llm_ia, cloud/azure), área nova `seguranca` com 4, 2 descartados |

Cobertura final da cat 01-06: **207/207, zero canal sem destino.**

Achados que mudam decisões, não só inventário:

1. **`llm_ia` estava deprioritizada por artefato de classificação.** A justificativa no yaml era
   "não há conteúdo real transcrito, só indexado" — mas havia 47 canais de IA/LLM parados no
   corpus sem subárea. Entre eles um `End-to-End AI Engineering Bootcamp` e a `Formação
   Engenheiro de Agentes de IA (Asimov)` — exatamente a formação AI Engineer que o gestor
   propôs. Prioridade 8 não se sustenta com esse dado.

2. **`ia_maths` é prioridade 2 e o Telegram não alimenta ela.** Depois de triar os 137,
   `calculo`, `algebra_linear` e `matematica_discreta` continuam com ZERO canais. O corpus tem 1
   curso de estatística e 1 de matemática de concurso. A fonte real teria que ser os livros
   O'Reilly (já listados em `sem_cobertura`) — o que muda o formato de trabalho: não há
   transcrição/unificação, é leitura.

3. **GCP não existe no corpus.** 29 canais de cloud, todos AWS/Azure/Linux/K8s, **nenhum de
   GCP** — justamente o stack real do trabalho (BigQuery, Vertex AI, Cloud Run do IAOps).
   Docker/Kubernetes/Terraform são transferíveis e cobrem parte do valor para IAOps; AWS/Azure
   específicos, quase nada. GCP precisa de fonte externa.

4. **Área `engenharia_software` não existia e tem 22 canais.** Arquitetura/Clean Code, testes/QA,
   Git. Argumento para prioridade alta: bate direto nos 4 pontos de senioridade do feedback do
   Guilherme e é aplicável já no trabalho atual (pipelines, agentes IAOps, deploy) — não é
   "bagagem extra" como `engenharia_dados`.

5. **Critério de descarte aplicado com consistência.** 24 dos 47 canais da cat 02 são
   monetização/agência/criação de conteúdo com IA — todos com `categoria_primaria: 02` mas
   secundária 09 (marketing) ou 11 (empreendedorismo), o que confirma a natureza. Isso aplica o
   critério do Luiz registrado desde o início do projeto (o corpus tem muito "ganhar dinheiro com
   IA" que foge de profissionalização real). Ficaram em `descartados_triagem` agrupados por
   motivo, auditáveis — se ele discordar de um, é só mover.

6. **Duplicatas confirmadas ou suspeitas:** `Mestre da IA — Engenharia de Prompts` (2 ids, mesmo
   nome), `Pro Level IA — Braullio Barros` (2 ids), e 3 suspeitas a confirmar na ementa (N8N
   Hashtag, AGENTE GPT Doug, Go DevOps/SREs). Além de 5 canais Full Cycle com sobreposição quase
   certa e 4 cursos de Linux básico redundantes — consolidar na etapa de ementa antes de
   transcrever qualquer um.

Blocos novos no `areas.yaml`: `contrato_unificacao` (CONTRATO de trabalho executável),
`descartados_triagem` (agrupado por motivo, auditável), `_a_escanear` (17 canais de nome genérico
resolvíveis lendo títulos, sem precisar do Luiz) e `decisoes_pendentes` (5 decisões que só o Luiz
pode tomar — a Fase 1 não começa sem elas).

### Estado da transcrição de Linguagens neste momento (2026-09-02)

Contagem real de módulos transcritos por curso, para não haver ambiguidade sobre o que está
pronto:

- **SQL**: 5 cursos com 10 módulos cada (SQL Impressionador, IFPB, Python+SQL Essentials, Master
  Modern SQL, Real-World SQL Projects) + 2 cursos com só o módulo 1 (SQL PowerBI Bootcamp, Query
  GA4/BigQuery). Estado inconsistente: os scripts 30/31 usaram `max_reais=10` por decisão
  pontual, antes da regra "módulo por módulo".
- **Python**: 5 cursos com só o módulo 1 (Luiz Otávio Miranda, Bruce Fonseca, Python Office, 100
  Days of Code, Asimov Intermediário) + 1 curso novo mapeado na Fase 0 ainda sem transcrição
  (ArjanCodes). Nenhum curso de Python completo.
- **Go**: 0 transcritos. A Fase 0 elevou de 2 para 7 candidatos.

O script `32_linguagens_expansao_python_sql.py` rodou em 2026-09-02 09:08–09:43 e concluiu com
sucesso o módulo 1 dos 7 cursos pendentes. Confirmado por checagem de processo às 17:5x: nenhum
`python.exe` ativo. O `status=PIPELINE_TRAVADO` que o healthcheck reportou de 11:16 até 17:09 é
**falso positivo** — `33_telegram_healthcheck.py` checa se existe algum `python.exe` vivo, não se
o script de transcrição específico está rodando. Corrigir essa checagem (comparar PID/linha de
comando) antes de confiar no healthcheck para decisão automática.

---

## Realinhamento 2026-10-05 — assinatura Claude encerra em 30/10/2026

Pedido explícito do Luiz: maximizar transcrição até o prazo, com 3 mudanças de arquitetura.

1. **Sem cap de módulo/janela deslizante.** `contrato_unificacao.janela_deslizante` fica
   obsoleto para a etapa de transcrição — transcrever o curso inteiro, não só 3 módulos à
   frente. A unificação/síntese continua depois, sem pressa, desacoplada do ritmo de
   transcrição ("depois vamos unificando").
2. **Tier 2 do corpus virou `areas:` de verdade** em `config/areas.yaml` (estava só planejado
   em `tiers_do_corpus`, nunca populado): `ecommerce_importacao`, `marketing_digital`,
   `vendas_negociacao`, `gestao_empreendedorismo`, `producao_midia_ferramentas` — gerados a
   partir de `data/canais_classificados.json` (categorias 08/09/10/11/13). Ainda sem
   ementa/grade — gerar antes de transcrever, mesmo fluxo do Tier 1 na Fase 0.
3. **Rescan por conteúdo de renda ativa/passiva fora do radar.** Achado: categoria 12
   (Finanças) misturava finança pessoal genérica com leilão de imóveis e renda fixa/FIIs
   (subáreas `imoveis_leiloes` e `investimentos`, que já existiam em
   `canais_classificados.json` mas estavam em Tier 3 "menos rigor"); categoria 19 (Hobby)
   tinha um cluster de reforma/construção/pedreiro com sinergia direta com leilão de imóvel
   (comprar barato, reformar, revender/alugar). Os dois clusters viraram a área nova
   `patrimonio_renda` em `areas.yaml`, no mesmo rigor do Tier 2. **Hobby/pessoal genérico
   (milhas, finanças pessoais, o resto da cat 19) continua sem prioridade nenhuma** — só
   entra se sobrar tempo com tudo o mais transcrito.

**Prioridade final (ordem de execução):** Tier 1 (continuar a fila já em andamento: SQL
módulos 4-6, Python, Go, computacao/linguagens_diversas, depois o resto do Tier 1) →
Tier 2 + `patrimonio_renda` → hobby/pessoal (sem prioridade).

**Nova regra operacional:** ao atingir 100% dos vídeos reais de um curso, sair do canal/grupo
no Telegram (leave via Telethon — reversível, não apaga nada de terceiro). Só depois de
confirmar que os `.md` estão de fato gravados em disco.

**Aviso de capacidade:** Whisper roda local (CPU, modelo `base`, sem custo de API) e o
processo é serial (uma sessão Telethon só, não pode rodar em paralelo). O corpus de
renda (Tier 1 + Tier 2 + patrimonio_renda) soma ~700+ canais — não é realista transcrever
tudo literalmente em 25 dias rodando numa única máquina. A meta é "o máximo que der" dentro
do prazo, na ordem de prioridade acima — não 100% de cobertura garantida.
