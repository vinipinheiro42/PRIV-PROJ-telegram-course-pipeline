# BRIEFING TELEGRAM — estado atual do pipeline

> **Documento vivo.** É o ponto de entrada do gatilho **"briefing telegram"**.
> Última atualização: **2026-10-06** (ver seção "Sessão de 2026-10-06" logo abaixo —
> as seções de 2026-09-25 e anteriores ficam como histórico; `STATUS_BARRA.md` continua
> desatualizado, método "top 10" antigo, não confiar nos números dele).
> **Regra para o gatilho "briefing telegram":** trazer de volta esta seção (estado da sessão
> mais recente) por completo, nos mínimos detalhes — não resumir/comprimir. O Luiz pediu
> explicitamente para não perder granularidade aqui.

## Sessão de 2026-10-07 — triagem doc-vs-transcrição + bug de idioma (PARADA ÀS 09:42)

### Estado ao parar

**Processo DEIXADO RODANDO:** PID **21812**, log
`SCRIPTS/scratch/logs/run_sql_idioma_por_curso_20261007_0655.out`. Estava em **31/38** às 09:33
(faltavam ~6, ~1h). Rodou a noite inteira sem crashar — primeira vez no projeto.
**Ao retomar:** conferir `tasklist /FI "PID eq 21812"` e a contagem real de `.md`
(`find TRANSCRICOES/LINGUAGENS/SQL -name "*.md" | wc -l` — eram **237** às 09:42).

### 1. Triagem doc-vs-transcrição virou passo obrigatório

Regra completa em `SCRIPTS/DOCS/prioridade.md` (seção "Triagem doc-vs-transcrição"). Classificar
cada módulo em **DOC** (teoria canônica → escrever da documentação com origem citável) /
**TRANSCREVER** (exemplo aplicado, contexto específico) / **MISTO**, logo após
`35_mapa_modulos.py` e antes de qualquer Whisper. **Na dúvida, transcreve.**

`36_transcrever_modulos.py` ganhou `--pular-modulos` e `--modulos`. Semântica conservadora:
só pula o vídeo se **todos** os módulos dele estiverem no corte.

**Decisão SQL: módulo 12 → DOC.** Modelagem/MER/normalização/álgebra relacional (67 vídeos
IFPB). Cortou 39 vídeos restantes (~14h de CPU). Mantidos os já transcritos `msg0010`–`msg0037`,
que incluem os exercícios práticos de modelagem no brModelo (`Exemplo1`, `Exemplo2`,
`Dicionário de Dados`, `Refinamento - Exemplo 1`) — esses são conteúdo aplicado, não teoria.
**Fonte a usar na síntese do módulo 12:** Elmasri & Navathe (*Fundamentals of Database Systems*),
que é o livro que o próprio curso do IFPB segue.

### 2. Qualidade do Whisper — `language` e `initial_prompt` (achado + erro + correção)

O script chamava `model.transcribe()` sem `language` e sem `initial_prompt`. Resultado medido no
módulo 12: `brModelo`→"bermodeiro", `ator`→"a torre", `auto-relacionamento`→"alto relacionamento".

**⚠️ Erro cometido e corrigido no mesmo dia:** a primeira correção fixou `language="pt"`
**global**, assumindo corpus todo PT-BR. **Errado** — metade dos cursos de SQL é em inglês
(M, RW, E, B, GA4). Forçar `pt` sobre áudio em inglês gera transcrição **pior que sem idioma
nenhum** (decoder entra em loop `"o que é do que é..."`, inventa palavras). 10 arquivos
(7 do M, 3 do RW) foram apagados e refeitos; os 14 do IFPB do mesmo run estavam corretos
e foram preservados.

**Implementação final:** `IDIOMA_CURSO` (dict sigla→idioma; **curso ausente = `None` =
autodetecção**, que é o seguro) + `PROMPT_DOMINIO` indexado por `(subárea, idioma)` + helper
`config_audio()`. Custo zero de tempo. **Ao abrir curso/subárea nova: conferir o idioma do
áudio ANTES de cadastrar; na dúvida, deixar fora do dict.**

Validado após a correção (mesmo vídeo `msg0019`): antes *"Olá, todos! Em este vídeo, vamos
discussar sobre subquadres"* → depois *"Hello everyone. In this video, we will discuss about
subquities..."*, zero ocorrência dos sintomas de loop/palavra inventada.

### 3. Decisão EM ABERTO — modelo Whisper `base` → `small`

Não implementada, aguardando o Luiz. `base` (74M params) ainda erra termo técnico ocasional
(`subqueries`→`subquities`). `small` (244M) resolveria, ao custo de **~2x o tempo** (~13min→
~25min por vídeo) — estimativa pela proporção típica entre os modelos, **não medida nesta
máquina**. Argumento a favor: o que resta transcrever é prático e em inglês, justamente o que
a documentação não substitui; e o corte do módulo 12 liberou folga de tempo.

### 4. Paralelismo — descartado com evidência

Não dá para rodar dois processos: sessão Telethon é única (`bit42_mod1`) e o Whisper é
CPU-bound. Dois processos geram `wrong session ID` e disputam CPU — ganho líquido negativo.

---

## Sessão de 2026-10-06, noite — 3º crash do dia, relançado às 20:39

**Achado ao checar de verdade (não confiar no texto desta seção antiga abaixo):** o processo
do restart2 (PID 18796, relançado às 14:04) **morreu silenciosamente às 14:51**, mesmo erro
recorrente (`wrong session ID` / conexão fechada pelo Telethon) — 3º crash do mesmo tipo hoje.
Ficou **~5h50 parado sem ninguém notar** (achado só às 20:36 ao checar `tasklist` de verdade
antes de confiar no briefing). Só 3/115 vídeos feitos no restart2 (msg0014,15,16).

**Relançado às 20:39** (PID **14572**, destacado via `Start-Process`, log
`run_sql_modulos7a13_restart3_20261006_203700.out`) — checklist de energia reconfirmado antes
(`standby-timeout-ac=0` ok; `LIDACTION` não expõe valor nesta máquina, Luiz confirmou tampa
aberta fisicamente). Retomou certo: 34 já no destino, **112 restantes**.

**Conta não fecha com "terminar até 5h30"**: a ~7-9min/vídeo (média histórica), 112 vídeos
pedem ~13-17h — não cabe nas ~9h disponíveis até 5h30. E dado o padrão de 3 crashes no mesmo
dia, há risco real de parar nocturno de novo sem detecção (nenhum cron de auto-retomada, por
decisão explícita — ver regra "Nunca retomar automaticamente" mais abaixo). **Primeira coisa a
checar ao retomar:** `tasklist /FI "IMAGENAME eq python*"` pra ver se o PID 14572 ainda existe,
e a contagem real de `.md` em `TRANSCRICOES/LINGUAGENS/SQL/` — não assumir que rodou a noite
toda só porque foi lançado.

---

## Sessão de 2026-10-06, tarde — processo travado + standby desprotegido, corrigidos

**O que achei:** o run de transcrição de SQL módulos 7-13 (`36_transcrever_modulos.py sql`,
relançado às 13:49 após restart anterior) ficou parado 4+ min no mesmo vídeo (`[2/116] IFPB
msg0014`), memória do processo caindo de 143MB para 19MB — sintoma de crash silencioso. O log
mostrava **3 ocorrências de `MemoryError` na decriptação MTProto do Telethon**
(`telethon/crypto/aes.py` → `AES.decrypt_ige`), nunca visto antes neste pipeline. Causa
provável: picos de alocação na decriptação de mensagens grandes — não investigado a fundo,
só contornado matando e relançando (comando é idempotente, retomou do ponto certo: 31
arquivos já no destino, 115 restantes).

**Achado mais grave:** `standby-timeout-ac` estava em **600s (10 min)**, não em 0 — apesar do
checklist abaixo (seção "Antes de disparar QUALQUER run longo") mandar desligar isso. É
exatamente a configuração que causou o incidente de 10h49 travado na noite de 02→03/09.
Corrigido agora (`powercfg /setacvalueindex SCHEME_CURRENT SUB_SLEEP STANDBYIDLE 0`). Não
ficou claro quando/por que voltou a 600s — hipótese: alguma atualização do Windows ou reboot
resetou o perfil de energia. **Vale checar de novo no início de toda sessão que for disparar
transcrição**, não assumir que o ajuste de 02/09 persiste.

`LIDACTION` não retornou nada na query desta máquina — não há configuração de tampa exposta
no esquema atual (possivelmente notebook sem esse subgrupo ativo, ou já coberto por outro
mecanismo). Não bloqueante, mas também não confirmado como protegido.

**Estado real por área (contagem de `.md` em `TRANSCRICOES/`, 2026-10-06 14:00):**

| Área | Arquivos .md |
|---|---|
| LINGUAGENS | 373 |
| MARKETING_DIGITAL | 214 (Tier 2, recém-gerado) |
| ANALISE_DADOS | 74 |
| PRODUCAO_MIDIA_FERRAMENTAS | 70 |
| CLAUDE | 55 |
| GESTAO_EMPREENDEDORISMO | 45 |
| ECOMMERCE_IMPORTACAO | 41 |
| VENDAS_NEGOCIACAO | 35 |
| PATRIMONIO_RENDA | 34 |
| CIENCIA_DE_DADOS / COMPUTACAO / ENGENHARIA_DE_DADOS / IA_MATHS / LLM_IA | 1 cada (ainda não começaram) |

**Processo rodando agora:** PID 18796, destacado, log
`SCRIPTS/scratch/logs/run_sql_modulos7a13_restart2_20261006_140433.out`, retomou normalmente
(sem erro no stderr desta vez), anti-suspensão ativo via `SetThreadExecutionState`.

**Contexto do realinhamento vigente** (ver `SCRIPTS/docs/prioridade.md`, seção
"Realinhamento 2026-10-05"): assinatura Claude encerra 30/10/2026 → transcrever sem cap de
módulo/janela (curso inteiro), Tier 2 (ecommerce/marketing/vendas/gestão/produção de mídia) e
`patrimonio_renda` (leilão de imóveis + reforma) viraram áreas de verdade. Ordem: Tier 1
(fila atual: SQL 7-13 → Python → Go → linguagens_diversas → resto Tier 1) → Tier 2 +
patrimônio_renda → hobby (zero prioridade). Ao fechar 100% de um curso, sair do canal no
Telegram (reversível), só depois de confirmar `.md` gravado em disco.

**Caminho canônico do repo:** `DOMINIOS/PESSOAL/INICIATIVAS/INICIATIVAS/05_TELEGRAM_PIPELINE`
(corrigido em `LOOPS/ESTUDO-TELEGRAM/loop.yaml` em 05/10 — a cópia em
`PROJETOS/_DE-MAIN-SYS/PESSOAIS/05_TELEGRAM_PIPELINE` é residual sem git, travada em 21/09,
**não usar**).

---

## 📦 Curso unificado de SQL gerado (2026-09-24/25) — fora da arquitetura deste pipeline

**O que aconteceu:** numa sessão separada (fluxo de classificação de canais do Telegram em
`MAIN_CLAUDE/PROJETOS/telegram-video-digest`, não este pipeline), o Luiz pediu pra unificar
os cursos de SQL já transcritos aqui num curso único só, seguindo `docs/PADRAO_AULA_DOCUMENTACAO.md`.
O resultado foi gerado **fora** de `05_TELEGRAM_PIPELINE`/`FORMACOES`, por pedido explícito dele,
em **`MAIN_SYS/PROJETOS/PESSOAIS/formacoes-unificadas/SQL/`**.

**Por que isso importa pra este pipeline:** não passou por `rebuild_area_notebook.py` nem
tocou `FORMACOES/07_LINGUAGENS/`. É uma frente paralela — mas o trabalho de síntese real (16
aulas completas, todas no padrão aula-documentação: índice numerado, teoria com fonte citada,
analogia, 15 exemplos por subtópico) já está feito e pode ser aproveitado/consultado quando a
etapa de síntese de SQL deste pipeline for retomada, em vez de refazer do zero.

**Entregáveis dessa frente:**
- 15 aulas + fluxograma geral (`AULA_01_fundamentos.md` a `AULA_16_fluxograma_geral.md`),
  `INDICE_MESTRE.md`, `SINTESE_SQL_UNIFICADA.md` (concatenado), `SQL_UNIFICADO.ipynb`.
- `mapa_curso.html` — grafo navegável usando o componente real `jsoncrack-react` (npm) via
  CDN de ESM (`esm.sh`), arquivo `.html` local, sem build/Node. Virou padrão pedido pelo Luiz
  pra **todo** roadmap de estudo ou documentação de projeto daqui pra frente (memória:
  `feedback_mapa_jsoncrack_roadmaps`).
- `progresso_transcricao.html` — barra de progresso por curso-fonte, **com os números reais
  contados agora** (não confiar em snapshot antigo).

**⚠️ Achado importante — `STATUS_BARRA.md` deste pipeline está desatualizado:** ele mostra os
5 cursos de SQL (Linguagens) como `10/10 (100%)`, usando a regra antiga de "até 10 vídeos por
curso" que foi abandonada no realinhamento de 02/09 (ver seção "Contexto estratégico" abaixo).
Contagem real feita em 2026-09-25 direto nas pastas `TRANSCRICOES/LINGUAGENS/SQL/CURSO_SQL_*`:

| Curso | Arquivos reais transcritos | Total do canal | Observação |
|---|---|---|---|
| I — SQL Impressionador | 42 | 828 | só a trilha [MySQL] (caps. 32-45) é escopo; dela, 11/14 capítulos feitos (faltam Views cap.42, Stored Procedures cap.44, Subqueries cap.45) |
| IFPB | 19 | 129 | numeração com lacunas (msg0089, 91-93, 95-98, 100 ausentes) |
| M — Master Modern SQL | 10 | 32 | só módulos 1-3; falta o que o curso deveria cobrir de exclusivo (window functions, materialized views, ACID) |
| E — Python/SQL Essentials | 7 | 54 (17 relevantes p/ SQL) | 7/17 = 41% do escopo SQL do curso |
| RW — Real-World SQL Projects | **0 no formato novo** | 30 | só existe versão legada (10 arquivos, `modulo_real_idxNN.md`), nunca migrada; dela só 2/5 estudos de caso reais eram aproveitáveis |

Isso deveria virar pendência de correção do `STATUS_BARRA.md`/futuro comando `status` do app
standalone — hoje ele mentiria "100%" pra SQL se alguém confiar nele sem checar.

**Decisão de escopo endurecida nessa frente (2026-09-24) — vale pra este pipeline também:**
o curso **B (The Complete SQL and Power BI Bootcamp)** foi removido **inteiramente** como
fonte, não só sua parte de BI — a regra antiga aqui (seção "Decisões de escopo adicionais",
mais abaixo) só cortava a parte de BI produtizada e mantinha a parte de linguagem pura; agora
o critério é o curso inteiro, pelo nome/natureza dele. Memória: `feedback_excluir_cursos_bi`.
Vale revisar se algum outro curso misto (SQL/Python + ferramenta de BI) mapeado neste pipeline
precisa do mesmo tratamento.

## 🚧 FRENTE ATIVA (2026-09-21) — transformar a esteira num app standalone, sem agente

**Motivo:** a conta Claude usada hoje é corporativa/temporária — a empresa vai descontinuá-la em
algum momento futuro (data não definida). Quando isso acontecer, o Luiz precisa continuar as
transcrições sozinho. Objetivo explícito dele: **"ajustar tudo o que eu não entendi e todas as
melhorias possíveis para rodar sem agente futuramente"** — não é só automatizar, é garantir que
nenhuma etapa da operação dependa de uma sessão de LLM interpretando log/contexto pra ele.

**Ainda não implementado — isto é o plano combinado, próxima sessão começa a construir.**

### Escopo decidido (conversa completa, não reabrir sem motivo novo)

**Dentro do app:**
1. `cursos` — lista completa de todos os cursos mapeados (todas áreas/subáreas), fonte:
   `areas.yaml` + `EMENTAS/`
2. `fila` — ordem de prioridade + posição de cada curso nela (fonte: `prioridade_areas`/
   `ordem_execucao_fase1` do `areas.yaml`)
3. `status` — status-progressão de todos os cursos de todas as áreas (a lógica de "2 barras por
   curso" já documentada mais abaixo neste arquivo, seção "Gatilho status-progressao")
4. `transcrever <area> <subarea>` — dispara a transcrição de verdade (Telethon + Whisper), sem
   precisar de mim na sessão
5. `doctor` — consolida os 3 comandos de diagnóstico manual de hoje (seção "PRIMEIRA COISA A
   FAZER" abaixo) num veredito só, sem precisar de alguém interpretando log bruto

**Fora do app, deliberadamente manual (decisão do Luiz, não esquecimento):**
- Classificação de canais — já fechada (207/207 mapeados), não será refeita
- Síntese/unificação (fundir cursos, aplicar padrão aula-documentação, gap-fill com origem) —
  o Luiz entra na pasta do curso e roda na mão. **Não vira chamada de LLM API embutida** — foi
  perguntado explicitamente e descartado.
- Geração de notebook (`rebuild_area_notebook.py`) — não entrou no escopo pedido, fica como está

**Decisões de arquitetura fechadas:**
- Roda **local** (notebook do Luiz), não migra pra nuvem.
- **Consolidar scripts existentes**, não reescrever do zero. Os canônicos pós-realinhamento
  (`34_ementa_subarea.py`, `35_mapa_modulos.py`, `36_transcrever_modulos.py`,
  `33_telegram_healthcheck.py`) viram os módulos internos do CLI novo (`SCRIPTS/cli.py`). O
  resto dos ~30 scripts numerados (pré-02/09: `14,15,18,21-32`) vai para
  `SCRIPTS/src/legacy/` — arquivado, não apagado.
- `fila`/`status` **leem direto dos arquivos** (yaml + contagem real de `.md`) a cada chamada —
  decisão explícita de não duplicar estado num arquivo separado, porque sem agente pra notar
  dessincronia isso é mais risco que ganho.
- `transcrever` cobre **só a linha canônica (34→35→36)** — Excel, SQL, Python, Go. Áreas ainda
  no formato antigo "top10" (Claude, Análise de Dados, Ciência de Dados) ficam **fora do app por
  enquanto** — dívida explícita a registrar no README, não pendência escondida.

**Melhorias a embutir no `transcrever`** (hoje são checklist manual no Luiz, viram código):
1. Gestão de energia automática: `LIDACTION 0` + `standby-timeout-ac 0` no início,
   restaurado no fim via try/finally (cobre crash) — elimina o incidente de 10h49 de 02→03/09
   por esquecimento do checklist manual.
2. Lock de sessão único: checa `tasklist` antes de iniciar, recusa rodar se já existe outro
   processo de transcrição ativo.
3. Fix do falso positivo do healthcheck: hoje `33_telegram_healthcheck.py` reporta
   `PIPELINE_TRAVADO` checando se existe *qualquer* `python.exe` vivo — trocar por
   comparação de PID/linha de comando específica do script de transcrição.
4. Parada segura via arquivo-sinal (`STOP`) checado entre vídeos, em vez de `taskkill /F` (que
   deixou `.session-journal` órfão da última vez, 01→02/09).

### Entregáveis planejados

| Entregável | Cobre |
|---|---|
| `SCRIPTS/cli.py` | `cursos`, `fila`, `status`, `transcrever`, `doctor` |
| Melhorias embutidas no `transcrever` | energia automática, lock de sessão, parada segura |
| `SCRIPTS/src/legacy/` | scripts pré-realinhamento arquivados (não apagados) |
| `docs/RUNBOOK.md` (novo) | sintoma → comando exato, pra seguir sem precisar interpretar log |
| `README.md` (raiz do repo) | setup do zero (.env, reautenticação Telegram), todos comandos do CLI, o que é manual (síntese) e por quê |
| Nota de aposentadoria do gatilho | marcar em `GATILHOS.md`/aqui que "briefing telegram" some quando o app estabilizar, substituído por `cli.py status` |

### Próximo passo combinado

Implementar `cli.py` primeiro, começando pelos comandos de leitura (`cursos`, `fila`, `status`),
validando cada um contra os números reais já conferidos em 2026-09-21 (Excel 126 arquivos, SQL
96, nenhum processo rodando, sem commits desde 03/09). Só depois disso, `transcrever` com as 4
melhorias embutidas. **Aguardando o Luiz retomar** — nada foi codificado ainda nesta sessão.

---

## ONDE PARAMOS (2026-09-09, fim de tarde/noite) — estado detalhado

### 1. Mapa de conceitos de Análise de Dados — criado e confirmado
Arquivo: `PESSOAL/INICIATIVAS/FORMACOES/MAPA_CONCEITOS_ANALISE_DADOS.md`. Decisão de
arquitetura confirmada pelo Luiz: **o objetivo é ensinar Análise de Dados, não comparar
FERRAMENTAS.** Excel é o veículo intuitivo pra ensinar todo conceito (higienização, ETL,
filtro, agregação, relacionamento etc.); quando a usabilidade do Excel esgota, migra pra SQL
(fácil, porque o conceito já está claro, só muda a sintaxe); Python vem por último, depois de
SQL sólido, porque serve a mais coisas além de análise. Por isso as 3 linguagens continuam
sendo transcritas de verdade — não é enfeite de comparação.

Mapa final: **18 blocos de conceito**, cada um ligando Excel + SQL (+ Python futuro):
1. Fundamentos (dado/tabela/BD) — Excel M1 · SQL M1
2. Explorar uma base pela 1ª vez — Excel M1 · SQL M1
3. Selecionar/formatar colunas — Excel M2 · SQL M1
4. Ordenar dados — Excel M6 · SQL M1
5. Filtrar dados — Excel M6/M8 · SQL M2
6. Fórmulas e cálculos básicos — Excel M4 · SQL M1
7. Agregação — Excel M10 · SQL M3
8. Agrupar e resumir — Excel M15 · SQL M3
9. Lógica condicional — Excel M9 · SQL M6
10. Relacionar tabelas — Excel M11/M7 · SQL M5 (aqui o Excel esgota — ponto de virada pro SQL)
11. Funções de texto — Excel M12 · SQL M4
12. Funções de data/hora — Excel M13 · SQL M4
13. Consultas/cálculos aninhados — Excel (parte M11/M17) · SQL M8
14. Séries/ranking/janelas móveis — Excel (parte M17) · SQL M9
15. Modelagem de dados — Excel M23 · SQL M12 (IFPB)
16. Visualização (sem BI produtizado) — Excel M16
17. Automação e reuso — Excel M21 · SQL M10 (fronteira onde Python extrapola análise)
18. Projeto aplicado end-to-end — Excel M20 · SQL M13

Fora do mapa mestre (vira anexo específico de cada ferramenta, não bloco compartilhado):
Excel M3/M14/M17(parte)/M18/M19/M22/M24/M25; SQL M7/M11/M14/M15.

### 2. Notebook mestre de Análise de Dados — blocos 1-3 escritos e revisados
Pasta: `PESSOAL/INICIATIVAS/FORMACOES/ANALISE_DADOS_MESTRE/`. Padrão de profundidade **v2**
(pedido explícito do Luiz: "o mais profundo possível") registrado em
`05_TELEGRAM_PIPELINE/docs/PADRAO_AULA_DOCUMENTACAO.md` (seção "Amplificação para o notebook
mestre"): 8-10 exemplos por nível (básico/intermediário/avançado) em vez de 5, diagramas/tabelas
visuais **embutidos na teoria** (não só no fechamento do bloco), teoria mais extensa com nuances,
`[conhecimento geral da área]` marcado onde a fonte não é um dos cursos sintetizados.

- **Bloco 1 (Fundamentos)** — `BLOCO_01_fundamentos.md`, 712 linhas, 5 subtópicos, 150 exemplos,
  5 diagramas (transformação dado→registro, erDiagram de banco relacional e-commerce, tabela
  arquivo×planilha×SGBD, tabela de tipos com consequência de erro, organograma de papéis
  projetista→DBA→usuários). ✅ revisado.
- **Bloco 2 (Explorar uma base)** — `BLOCO_02_explorar_base.md`, 751 linhas, 5 subtópicos, 300
  exemplos (10/nível), 5 diagramas. ✅.
- **Bloco 3 (Selecionar/formatar colunas)** — `BLOCO_03_selecionar_formatar.md`, 730 linhas, 5
  subtópicos, 150 exemplos, 5 diagramas. ✅.
- **Blocos 4-18** — 🔒 ainda não escritos. Dependem de transcrição que não existia na hora (Excel
  módulos 4-6 estava rodando); agora que Excel 4-6 fechou 100%, dá pra escrever os blocos que
  usam só Excel + SQL módulos 1-3 (ex.: bloco 4 Ordenar, bloco 6 Fórmulas). Blocos que dependem
  de SQL módulos 4-6 (5 Filtrar-parte-SQL-M2 já tem fonte; 7 Agregação já tem SQL M3; mas 9
  Lógica-condicional precisa SQL M6, 10 Relacionar precisa SQL M5 — **mapeados mas não
  transcritos ainda**, ver seção 4) continuam bloqueados.

### 3. Notebooks por ferramenta (janela 1-3) — gerados, formato "texto corrido"
Script: `PERMANEO/../FORMACOES/rebuild_area_notebook.py` (⚠️ apaga outros `.ipynb` da MESMA pasta
de destino — sempre usar pasta isolada por ferramenta).
- `FORMACOES/07_LINGUAGENS/EXCEL/EXCEL_modulos_1_3.ipynb` — a partir de `SINTESE_EXCEL_MODULOS_1_3.md`.
- `FORMACOES/07_LINGUAGENS/SQL/SQL_modulos_1_3.ipynb` — a partir de `SINTESE_SQL_MODULOS_1_3.md`.
- Notebook antigo `FORMACOES/07_LINGUAGENS/LINGUAGENS_unificado.ipynb` (pré-existente, outro
  formato/escopo) **intocado**.
- **Pendência conhecida:** esses dois `.ipynb` ainda estão no formato "síntese em texto corrido",
  não no padrão Aula-Documentação completo (15 exemplos/subtópico, mini-projeto, mermaid) — só a
  Seção 11 do notebook antigo de Linguagens tinha isso antes. Decisão de prioridade em aberto.

### 4. Pipeline de transcrição — estado exato por subárea

**EXCEL — módulos 1-6, 100% completo (129 arquivos, 0 pendências)**
```
janela 1-3: CURSO_EXCEL_01 34/34 · CURSO_EXCEL_02 20/20 · CURSO_EXCEL_03 4/4 (100%, 1 gap
            permanente fora da janela: msg0036, corte determinístico do Telegram)
janela 4-6: 71/71 (100%, 0 falhas na versão final) — CURSO_EXCEL_01 67 arquivos total,
            CURSO_EXCEL_02 55, CURSO_EXCEL_03 4
```
Regras de atribuição módulo↔vídeo completas para módulos 1-6 em `35_mapa_modulos.py`
(`REGRAS_EXCEL`). Módulos 7+ **ainda não têm regra nem mapa** — próximo passo natural.

**SQL — módulos 1-3, 100% completo (96 arquivos). Módulos 4-6 mapeados, NÃO transcritos ainda.**
```
janela 1-3: I 42/42 · IFPB 19/19 (com backfill de 15 vídeos após 2 quedas de conexão +
            timeouts em vídeos grandes) · M 10/10 · E 7/7 · B 18/18 — 100%
janela 4-6: MAPA_MODULOS_sql.yaml já gerado — Módulo 4 (texto/data+variáveis): 15 vídeos
            (I:14, E:1) · Módulo 5 (JOINs): 20 vídeos (I:9, IFPB:7, M:1, E:1, B:2) · Módulo 6
            (condicionais): 6 vídeos (I:5, E:1) · TOTAL 41 vídeos únicos — AINDA NÃO
            DISPARADO (regras escritas e mapa validado, transcrição pendente)
```
Achado retido: `CURSO_SQL_06_Bootcamp_Power_BI/msg0014` (título "Filtering with WHERE") é na
verdade conteúdo de Redux Toolkit/React — não usado como fonte, mas sinaliza possível
desalinhamento título↔conteúdo nesse curso específico. Vale escanear antes de confiar cegamente
em módulos futuros que dependam dele.

### 5. Canais Telegram — 42 novos detectados, decisão pendente
Rodei `01_listar_canais.py` (ajustado pra usar a sessão `bit42_mod1` já autenticada, em vez da
sessão `bit42` inexistente — fix aplicado no próprio script). Resultado: **931 canais/grupos**
seguidos hoje, contra 921 no último `canais_classificados.json`. Comparando por `canal_id`:
**42 genuinamente novos** (não é o mesmo que "não está em areas.yaml" — a maioria dos 931 é vida
pessoal, fora do corpus técnico).

Dos 42, **14 são candidatos técnicos relevantes**, aguardando decisão do Luiz sobre inclusão em
`areas.yaml`:

| Canal | ID | Área candidata |
|---|---|---|
| Claude Code na prática — Asimov Academy | 4398662086 | `claude` |
| Engenharia de Prompts com IA — André Iacono | 4459727630 | `llm_ia` |
| Projeto Copiloto — Lucas Rosa | 3716882403 | `llm_ia` (confirmar se é agente IA ou GitHub Copilot) |
| Algoritmos Academy - Modela IA | 4315722541 | `computacao` ou `llm_ia` |
| MÉTODO ADT - AI-Driven Testing — Fernando Papito | 3782654476 | `engenharia_software` |
| DevDojo | 3391047395 | `engenharia_software` |
| Automação com IA — Adapta | 4368421604 | `llm_ia` |
| Automações Inteligentes — Vitor Albuquerque | 4414850372 | `llm_ia` |
| Full Cycle 3.0 - School of Net | 1808574783 | `engenharia_software` (checar duplicata — Full Cycle já tem outros IDs mapeados) |
| Go Expert | 1969370984 | `linguagens/go` |
| Golang KodeKloud - Copia | 1805909060 | `linguagens/go` (nome "Copia" — checar duplicata) |
| Imersão DevOps && Cloud - 02 | 1562589518 | `cloud` |
| Extensões Chrome/Edge — Vinicius Barboza | 1879958628 | `engenharia_software` ou `computacao/linguagens_diversas` |
| Log2Base2 - Copia | 1529698009 | `computacao/algoritmos_estruturas` (nome "Copia" — checar duplicata) |

Os outros 28 dos 42 são pessoais (bebê, cachorro, cozinha, fotografia, concursos, marketing
"fique rico" etc.) e não entram no corpus técnico — lista completa está no `canais.txt` gerado
em `SCRIPTS/canais.txt`, se precisar conferir de novo.

**⚠️ Nota operacional:** rodar `01_listar_canais.py` usa a MESMA sessão Telethon
(`bit42_mod1`) da transcrição — não pode rodar em paralelo com nenhum script de
transcrição/scan ativo. Nesta sessão, pausei a transcrição 2x (Stop-Process + relançar depois,
idempotente) pra rodar essa listagem.

### Próximos passos, em ordem de prioridade
1. **Decidir os 14 canais candidatos** (tabela acima) — adicionar ao `areas.yaml` ou descartar.
2. **Disparar a transcrição de SQL módulos 4-6** (41 vídeos, mapa já pronto e validado).
3. **Escrever a Etapa 1.5 (síntese) de Excel módulos 4-6** — ainda não feita, só a transcrição
   bruta existe.
4. **Escrever os blocos 4-18 do notebook mestre** conforme cada um ganhar fonte transcrita.
5. Depois: mapear/transcrever Excel módulos 7+ e continuar a janela deslizante.

---

## Sessão de 2026-09-09 (início do dia) — Etapa 1.5 (síntese) feita pela primeira vez de verdade

Descoberta: os `modulo_01/02/03.md` que já existiam em `UNIFICADO/` (Excel) eram só
**concatenação bruta** das transcrições, não a fusão exigida pelo CONTRATO (explicação única
por subtópico, procedência, exemplos creditados). A Etapa 1.5 nunca tinha sido feita de verdade
para o método novo — nem para Excel. Corrigido agora:

- `UNIFICADO/SINTESE_EXCEL_MODULOS_1_3.md` — 32/32 subtópicos cobertos. Gap real (não gap-fill
  conhecido): subtópico 2.2 (Alinhamento e Bordas) sem conteúdo do Impressionador — depende do
  `msg0036` que nunca baixou (corte determinístico do Telegram, ver acima). Sinalizado no texto,
  não fabricado.
- `UNIFICADO/SINTESE_SQL_MODULOS_1_3.md` — 21/21 subtópicos cobertos. **Anomalia de dado
  encontrada:** `CURSO_SQL_06_Bootcamp_Power_BI/msg0014` (título "Filtering with WHERE") na
  verdade é uma aula de **Redux Toolkit/React** — nada a ver com SQL. Não foi usado como fonte.
  Isso levanta suspeita de mais desalinhamento título↔conteúdo nesse curso especificamente —
  vale escanear os outros vídeos dele antes de confiar cegamente nos próximos módulos.
- `SINTESE_SQL.md` (antigo, método Top-10) marcado como legado/congelado no topo do arquivo.

**Plano de fundo (pedido do Luiz, 2026-09-08):** o objetivo final são 4 notebooks — Excel, SQL,
Python, e um introdutório de Análise de Dados combinando os 3. Isso só fecha depois que CADA
linguagem passar por TODOS os módulos da respectiva grade, não só a janela 1-3. Próximo passo:
continuar a janela deslizante (módulos 4-6) em Excel e SQL.

## Gatilho "status-progressao"

Quando o Luiz pedir **"status-progressao"** (ou variantes: "barra de progresso de todos os
cursos", "status de todos os cursos de todas as subareas"), montar a barra de progresso
**curso a curso, de TODAS as áreas** em `TRANSCRICOES/` — não só a área em foco na conversa.
Não agregar por área só; listar cada `CURSO_*` individualmente.

Passos:
1. `ls TRANSCRICOES/` — listar todas as áreas existentes (hoje: ANALISE_DADOS, CIENCIA_DE_DADOS,
   CLAUDE, COMPUTACAO, ENGENHARIA_DE_DADOS, IA_MATHS, LINGUAGENS, LLM_IA — mas checar se surgiram
   novas).
2. Para cada área, `find <area> -maxdepth 1 -type d -iname "CURSO_*"` (mais subpastas tipo
   EXCEL/SQL na área LINGUAGENS, que usam `CURSO_EXCEL_*`/`CURSO_SQL_*` dentro delas).
3. Para cada curso, contar arquivos `.md` transcritos.
4. **Cada curso leva DUAS barras, não uma** (decisão 2026-09-08 — evita o "100%" enganoso):
   - **janela atual**: transcrito vs. total mapeado para os módulos já aprovados na grade
     (`MAPA_MODULOS_<subarea>.yaml`) — é o que normalmente bate 100% primeiro.
   - **curso inteiro**: transcrito vs. total real do curso (via ementa, `videos encontrados: **N**`
     no cabeçalho do arquivo em `EMENTAS/`). Para o Impressionador de SQL, "curso inteiro" e
     "track usado" são diferentes: só o track MySQL (caps. 32-45, ~97 vídeos) é espinha dorsal;
     os outros ~730 vídeos (SQL Server/PostgreSQL/Oracle) são escopo à parte (módulo 15,
     apêndice de sintaxe) e NUNCA vão contar como "pendente" da mesma forma — deixar isso
     explícito no texto quando for o caso.
   - **Só calcular % se o total for conhecido** (ementa gerada, ou cap fixo por desenho do
     script — ex.: os scripts `*_top10.py` capam em 10 vídeos por design). Sem total conhecido
     (áreas sem ementa, ex. CLAUDE), mostrar só a contagem bruta, nunca fabricar um percentual.
5. Separar visualmente: pipeline novo (grade por módulo, pós-realinhamento 02/09) vs. pastas
   legadas do método antigo ("Top 10", pré-02/09) — são estruturas diferentes convivendo no
   mesmo `TRANSCRICOES/`.
6. Sinalizar cursos travados/parados sem razão aparente (ex.: os "top10" que pararam no vídeo 1).

Ver [[feedback_status_cursos_todas_areas]] na memória — mesmo espírito, agora formalizado como
gatilho de comando exato.

## Sessão de 2026-09-07 — resumo

1. **Grade SQL montada e aprovada:** `UNIFICADO/GRADE_sql.md` — MySQL (track do Impressionador,
   caps. 32-45) como espinha dorsal; SQL Server/PostgreSQL/Oracle do mesmo curso viram módulo 15
   (apêndice de sintaxe) em vez de módulos duplicados. Decisão confirmada pelo Luiz.
2. **`35_mapa_modulos.py` e `36_transcrever_modulos.py` adaptados** para aceitar `sql` além de
   `excel` — regras de atribuição capítulo→módulo escritas para 5 cursos (I, IFPB, M, E, B) nos
   módulos 1-3. RW (Real-World SQL Projects) fica de fora por enquanto — é conteúdo do módulo 13
   (PROJETOS aplicados), não de fundamentos.
3. **`MAPA_MODULOS_sql.yaml` gerado**: 96 vídeos únicos cobrindo módulos 1-3.
4. **Run de transcrição SQL disparado** (destacado, PID 40764) — estimativa 11-14h pela média
   observada no Excel (~7-9min/vídeo). Notebook na tomada, `standby-timeout-ac=0` já ativo.
> O arquivo `BRIEFING_TELEGRAM_2026-08-31.md` é histórico congelado — não usar como estado atual.

## Sessão de 2026-09-06 — resumo

1. **Run da noite de 02→03/09 tinha terminado** (13h46, suspensão bateu de novo apesar das duas
   proteções — mesmo padrão já documentado abaixo). Resultado: 58/59 módulos 1-3 do Excel.
2. **`msg0036` diagnosticado como gap permanente, não flakiness.** Rodei 2 tentativas completas
   (8 fresh downloads no total, com reconexão + backoff exponencial) e todas truncaram no
   **mesmo byte exato** (40.769.596 de 141.507.282 esperados). Corte determinístico e idêntico
   descarta problema de rede/sessão — indica que o canal restringe download completo via API
   (hipótese: proteção contra encaminhamento/salvamento naquele chat). **Retry automático não
   resolve isso.** Se quiser esse vídeo específico, only manual (baixar pelo app oficial /
   gravar tela).
3. **Bug real corrigido em `36_transcrever_modulos.py`:** `download_media` podia retornar
   silenciosamente um arquivo truncado sem lançar exceção — o script agora valida o tamanho
   baixado contra `msg.media.document.size` e só aceita o arquivo se bater. Sem essa validação,
   um vídeo truncado não fica visível como erro nítido (o antigo `InvalidDataError` do ffmpeg
   escondia a causa raiz).
4. **Fila desengargalada em SQL:** rodei `34_ementa_subarea.py linguagens sql` —
   **957 vídeos em 7 cursos** indexados, ementas + `_INDICE.md` gerados em
   `TRANSCRICOES/LINGUAGENS/EMENTAS/`.
5. **Parei antes de gerar `GRADE_sql.md`** — isso exige ler as ementas e decidir a estrutura de
   módulos (curadoria pedagógica), o mesmo tipo de decisão que o doc já trata como do Luiz, não
   mecânica. Próximo passo pede sua leitura/aprovação da grade antes de rodar `35_mapa_modulos.py`.

---

---

## 🔔 LEMBRETES ATIVOS — surgir em TODO briefing telegram

Estes itens **precisam aparecer na resposta do briefing**, não ficar enterrados no arquivo.
Remover da lista só quando resolvidos.

### 1. Antes de disparar QUALQUER run longo: desligar suspensão ao fechar a tampa

Pedido explícito do Luiz (2026-09-03) para ser lembrado sempre. Foi o que venceu as duas
proteções de energia na noite de 02→03/09 e custou **10h49 de tempo de parede em um único
vídeo** — sem perder progresso, mas parando a máquina.

```powershell
# 0 = nao fazer nada ao fechar a tampa (perfil AC)
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 0
powercfg /setactive SCHEME_CURRENT
powercfg /query SCHEME_CURRENT SUB_BUTTONS LIDACTION   # conferir: deve dar 0x00000000
```

Restaurar depois do run: `powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 1`
(+ `powercfg /setactive SCHEME_CURRENT`).

Checklist completo de run longo:
- [ ] `LIDACTION 0` (acima) — **é o que faltou em 02/09**
- [ ] `standby-timeout-ac 0` (já aplicado, conferir se ainda está)
- [ ] notebook **na tomada** (o perfil de bateria não foi alterado de propósito)
- [ ] nenhum outro script de Telegram rodando: `tasklist /FI "IMAGENAME eq python*"`
- [ ] rodar **destacado** (`Start-Process`), não como background do Claude — o background do
      harness foi morto em 02/09 às 19:47 no meio do job

### 2. Restaurar energia quando os runs longos acabarem

`powercfg /change standby-timeout-ac 10` (era o valor original) — e `LIDACTION 1` se tiver
mexido.

---

## PRIMEIRA COISA A FAZER no gatilho "briefing telegram"

O estado real está no disco, não neste texto. **Rode estes 3 comandos antes de responder qualquer coisa** — o job da noite de 02/09 provavelmente terminou e este arquivo estará desatualizado:

```bash
cd Desktop/VINI/PESSOAL/INICIATIVAS/05_TELEGRAM_PIPELINE/SCRIPTS

# 1) progresso da transcricao de Excel modulos 1-3
echo "OK: $(grep -c '    OK ' scratch/logs/transcrever_modulos_excel.log) | ERRO: $(grep -c '    ERRO' scratch/logs/transcrever_modulos_excel.log) | destino: $(find ../TRANSCRICOES/LINGUAGENS/EXCEL -name '*.md' | wc -l)/59"

# 2) terminou limpo? (procurar a linha '=== FIM')
tail -5 scratch/logs/transcrever_modulos_excel.log

# 3) sobrou algum processo rodando?
tasklist /FI "IMAGENAME eq python*"
```

Depois disso, o comando canônico para retomar/completar é sempre o mesmo — ele é **idempotente**, pula o que já existe e refaz só o que falta:

```bash
python src/transcribe/36_transcrever_modulos.py excel
```

---

## Onde paramos (02/09/2026, 22:05)

### Transcrição de Excel — módulos 1, 2 e 3 (bootstrap da janela deslizante)

| | |
|---|---|
| Meta do bootstrap | 59 vídeos (módulos 1, 2, 3 da `GRADE_excel.md`) |
| No destino às 22:05 | **51 de 59** |
| Concluídos no run atual | 29 OK |
| Falhas | **1** (ver abaixo) |
| Processo | PID 15684, **destacado** — sobrevive a fechar o terminal |
| Previsão de término | ~22:45 de 02/09 |

Dos 59: 22 já existiam de runs anteriores e foram **migrados** (sem baixar nada); o resto está sendo transcrito.

### A falha que precisa de um passe extra

`msg0036 — "Alinhamento e Bordas"` (Impressionador, cap 05, módulo 2):

```
InvalidDataError: Invalid data found when processing input ... 36.mp4
```

Download veio **truncado** (falhou em 2 min, rápido demais para vídeo real). O vídeo no Telegram está íntegro — quebrou a transferência. No stderr aparece:

```
Server closed the connection: 0 bytes read on a total of 8 expected bytes
Security error: Server replied with a wrong session ID
```

Esse `wrong session ID` é **o mesmo sintoma do incidente de 26h de 01→02/09**. A diferença: agora **não travou o run** — o `connection_retries=10` recuperou e os 29 vídeos seguintes passaram. A proteção funcionou, degradou 1 vídeo em vez de pendurar tudo.

**Como resolver:** rodar o comando canônico de novo. Como não gravou arquivo de destino, o resume retoma exatamente esse vídeo.

**A investigar se reaparecer:** a hipótese é resíduo do kill forçado das 19:47 (que não fechou a sessão Telethon limpamente). Se o `wrong session ID` voltar num run que **não** teve kill no meio, é outra causa e merece investigação — provavelmente duas conexões na mesma sessão `bit42_mod1`.

---

## Próximo passo depois que a transcrição fechar

**Etapa 1.5 — unificar os módulos 1, 2 e 3** num `.ipynb`, seguindo o CONTRATO:

- explicação **única** por subtópico (fundida quando 2+ cursos cobrem o mesmo)
- **todos** os exemplos aplicados preservados e creditados por curso
- **procedência obrigatória** por subtópico (`> fontes:` / `> exemplos:`)
- os 2 `⚠️ gap-fill` da grade precisam ser escritos com origem verificável:
  - **5.9** tipos de erro do Excel → `support.microsoft.com` (a grade tem a URL exata)
  - **21.14** VBA além da gravação → `learn.microsoft.com` (só entra no módulo 21, não agora)

Referência de formato: `docs/PADRAO_AULA_DOCUMENTACAO.md`.

Depois de entregue: o Luiz estuda o módulo 1 → aí unifica o módulo 4 (janela deslizante de 3).

---

## Configuração de energia — ATENÇÃO, foi alterada

Para o job sobreviver a noite, **desliguei a suspensão no AC**. A causa raiz do incidente de 26h não era hibernação (essa já estava em "nunca") — era **suspensão S0 com timeout de 10 min no AC**.

| Configuração | Valor original | Valor atual |
|---|---|---|
| `standby-timeout-ac` | 600s (10 min) | **0 (nunca)** |
| `hibernate-timeout-ac` | 0 (já era nunca) | 0 (nunca) |
| `disk-timeout-ac` | (não anotado) | 0 (nunca) |
| `standby-timeout-dc` (bateria) | 180s (3 min) | **não alterado** |

**Restaurar quando não houver mais runs longos:**

```powershell
powercfg /change standby-timeout-ac 10
```

A bateria não foi tocada de propósito — deixar a máquina sem suspender no DC drenaria a bateria até zero. **Manter na tomada durante runs longos.**

O script também trava a suspensão por conta própria (`SetThreadExecutionState`) enquanto roda, e reverte sozinho ao terminar. São duas camadas independentes.

### ⚠️ MAS NÃO FOI SUFICIENTE — comprovado na noite de 02→03/09

Mesmo com `standby-timeout-ac 0` **e** `SetThreadExecutionState` ativo, a máquina suspendeu
durante a noite. Prova no log:

```
[27/33] msg0034 iniciado  02/09 22:03:24
        concluído         03/09 08:52:27   ← 10h49 para um vídeo de 56MB
```

**O que faltou:** só desliguei os *timeouts de inatividade*. A **ação de fechar a tampa**
(`lidaction`) é configuração SEPARADA e não foi alterada — se a tampa fechar, suspende
independente de timeout. Também não foi verificado se algo dispara suspensão manual.

Para cobrir de verdade num próximo run longo:

```powershell
# nao suspender ao fechar a tampa (AC). 0=nada, 1=suspender, 2=hibernar, 3=desligar
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 0
powercfg /setactive SCHEME_CURRENT
# conferir
powercfg /query SCHEME_CURRENT SUB_BUTTONS LIDACTION
```
Restaurar depois com `LIDACTION 1`.

**Consequência importante para o design do pipeline:** o timeout de 45min por vídeo NÃO
protege contra suspensão. `asyncio.wait_for` conta pelo clock do event loop, que congela junto
com a máquina — mesma limitação já documentada para o `Start-Sleep` dos watchers. O timeout
serve para travamento de REDE; suspensão é outro problema e só se resolve no perfil de energia.

**O lado bom:** suspensão não corrompe o run. O processo congelou e retomou o mesmo vídeo do
ponto onde estava, sem perder nada. Suspensão custa tempo de parede, não progresso.

---

## Contexto estratégico (o que mudou em 02/09)

Sessão longa, com realinhamento de CONTRATO + Fase 0 completa. O registro detalhado está em `SCRIPTS/docs/prioridade.md` (seção "Realinhamento 2026-09-02"). Resumo:

1. **"Top 10 cursos" eliminado.** Unidade de trabalho = **subárea × módulo**, sem cap.
2. **A grade vem das ementas, não das transcrições** (etapa 4.5). Ler títulos antes de qualquer Whisper.
3. **Janela deslizante de 3 módulos** substitui a trava de estudo — nunca ficar bloqueado esperando unificação.
4. **O `.ipynb` é documento vivo** com 5 origens (curso, repo GitHub, artigo, doc oficial, gap-fill) → **procedência por subtópico virou obrigatória**, marcador + origem sempre juntos.
5. **Fase 0:** mapeamento de 207/207 canais técnicos (era 72). `llm_ia` subiu de 8 → 3; `ia_maths` em standby (o corpus não alimenta); GCP sem cobertura nenhuma.
6. **Tiers do corpus inteiro:** 921/921 canais alocados. Tier 1 (207) em execução; tier 4 (85, hobby) fora do processo; idiomas (29) excluídos.

### Fila depois de Excel

`ordem_execucao_fase1` em `areas.yaml` (**atualizado 2026-09-07**, pedido do Luiz): a fila
Excel→SQL→Python→Go ganhou 2 passos extras no fim —

**Excel → SQL → Python → Go → `computacao/linguagens_diversas` → `analise_dados`**

| Subárea | Cursos ativos | Estado |
|---|---|---|
| excel | 3 (+1 descartado) | ✅ ementa · ✅ grade · transcrição módulos 1-3: 58/59 |
| sql | 7 (RW fora do escopo módulos 1-3, entra no módulo 13) | ✅ ementa (1189 vídeos) · ✅ grade (`GRADE_sql.md`, MySQL como espinha dorsal) · módulos 1-3 em transcrição (96 vídeos) |
| python | 6 | todos com só o módulo 1 mapeado. **Ementa ainda não gerada** |
| go | 7 | nada transcrito (Fase 0 subiu de 2 para 7 candidatos) |
| **computacao/linguagens_diversas** *(nova, 2026-09-07)* | 14 (+1 descartado) | Kotlin, C#, Java, C/C++, Lua, ASP, mobile etc. — **movida de `linguagens/outras_linguagens`** por pedido do Luiz. Nada transcrito ainda |
| **analise_dados** | 5 (+1 nicho) | **escopo restrito** (decisão 2026-09-07): sem FERRAMENTAS de BI produtizadas (Power BI/Qlik/Looker/Tableau/Metabase) — só matplotlib, seaborn e FERRAMENTAS de código de data science, mesma regra já aplicada em `linguagens`. Nada transcrito ainda |

Para gerar a ementa de uma subárea nova:
```bash
python src/scan/34_ementa_subarea.py <area> <subarea>
# ex: python src/scan/34_ementa_subarea.py computacao linguagens_diversas
```

---

## Pendências abertas (nenhuma bloqueia a retomada)

- [ ] **Passe de recuperação** do `msg0036` (comando canônico acima)
- [ ] **Push** dos commits locais — repo é pessoal, **sempre `v1ni42`**:
      `gh auth switch --hostname github.com --user v1ni42` antes de qualquer push
- [ ] **Excel legado duplicado**: os originais continuam em `TRANSCRICOES/ANALISE_DADOS/CURSO_10-13`. Eu **copiei** para `LINGUAGENS/EXCEL/`, não movi — nada foi destruído. Limpar os antigos é decisão do Luiz.
- [ ] **`CURSO_13_Imersao_Excel_Karine_Lagos`** ficou órfão em ANALISE_DADOS — o curso foi descartado (é funil de lançamento com 4 vídeos, não curso)
- [ ] **Restaurar energia** quando acabarem os runs longos
- [ ] **`GATILHOS.md` não existe** em `Desktop/MAIN/MAIN_CLAUDE/`, mas o `MAIN/CLAUDE.md` manda consultá-lo. Referência quebrada no hub — decidir se cria ou remove a menção
- [ ] **Healthcheck com falso positivo**: `33_telegram_healthcheck.py` reporta `PIPELINE_TRAVADO` checando se existe *qualquer* `python.exe` vivo, não o script específico. Deu falso positivo por 6h em 02/09. Corrigir para comparar PID/linha de comando

---

## Regras que não podem ser esquecidas

- **Git:** este repo é **pessoal**. Autoria `v1ni42 <lva.pinheiro@outlook.com>` (override local já aplicado). Em 02/09 o histórico foi reescrito para remover o e-mail corporativo dos 7 commits antigos, e o force-push já foi feito. **Nunca commitar/pushar aqui com a conta corporativa.** Backup do histórico antigo: `telegram-pipeline-backup.bundle` no scratchpad da sessão.
- **Sessão Telethon:** só existe `bit42_mod1`. **Não rodar dois scripts de Telegram ao mesmo tempo** — SQLite da sessão trava e gera `wrong session ID`. Checar antes: `tasklist /FI "IMAGENAME eq python*"`.
- **Trava de estudo:** nunca avançar a janela sem o Luiz confirmar que estudou o módulo.
- **Gap-fill:** marcador `⚠️ gap-fill` **e** origem verificável, sempre juntos. Proibido escrever de memória sem fonte citável.
