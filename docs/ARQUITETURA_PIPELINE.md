# Arquitetura do Pipeline — Telegram Course Pipeline

Documento de referência de como o projeto inteiro funciona, ponta a ponta: da autenticação
no Telegram até o notebook de estudo pronto. Complementa `README.md` (setup/comandos) e
`SCRIPTS/docs/prioridade.md` (racional de priorização e decisões).

## O produto final é UM notebook por subárea, não um por curso

Ponto que orienta toda a arquitetura abaixo: o pipeline existe para consolidar todo o
conteúdo relevante de uma subárea (ex: Linguagens/SQL) — todos os seus cursos priorizados —
num único `.ipynb`, com repetição de conteúdo entre cursos fundida e conteúdo complementar
preservado. A transcrição bruta por curso (`TRANSCRICOES/<AREA>/CURSO_NN_<nome>/`) é
matéria-prima intermediária; o produto final é a síntese deduplicada
(`TRANSCRICOES/<AREA>/UNIFICADO/SINTESE_<subarea>.md`) e o notebook gerado a partir dela.

## Visão geral

```mermaid
flowchart TD
    subgraph AUTH["1 · Autenticação Telegram"]
        A1["python-dotenv lê .env<br/>TELEGRAM_API_ID / TELEGRAM_API_HASH"]
        A2["TelegramClient(session, API_ID, API_HASH)<br/>Telethon"]
        A3{"sessions/*.session<br/>já existe?"}
        A4["Login interativo<br/>(telefone + código SMS)"]
        A5[".session salvo em SCRIPTS/sessions/<br/>(gitignored, reaproveitado depois)"]
        A1 --> A2 --> A3
        A3 -- não --> A4 --> A5
        A3 -- sim --> A6["Conecta direto, sem prompt"]
    end

    subgraph SCAN["2 · Scan — mapear o corpus (src/scan/)"]
        S1["01_listar_canais.py<br/>lista todos canais/grupos seguidos → canais.txt"]
        S2["04_escanear_canal.py / 05_indice_canal.py<br/>lê mensagens/índice de 1 canal, sem baixar mídia"]
        S3["06 a 09, 16, 17, 20<br/>varreduras específicas (dados, paternidade,<br/>ementa, contagem por subárea)"]
        S1 --> S2 --> S3
    end

    subgraph CLASSIFY["3 · Classify — taxonomia (src/classify/)"]
        C1["02_categorizar_canais.py<br/>classifica cada canal: categoria + subárea + confiança"]
        C2["12_relatorio_classificacao.py<br/>consolida canais.txt + classificacao.txt<br/>→ SCRIPTS/data/canais_classificados.json"]
        C3["10_comparar_duplicatas.py /<br/>11_apagar_duplicatas.py<br/>detecta e remove canais duplicados"]
        C4["13_apagar_categoria.py<br/>sai de canais de uma categoria inteira<br/>(protege confiança baixa por padrão)"]
        C1 --> C2 --> C3 --> C4
    end

    subgraph CFG["Config — fonte de verdade"]
        CF["SCRIPTS/config/areas.yaml<br/>AREA > SUBAREA > canal, prioridades,<br/>regra de vídeo-saudação x conteúdo real"]
    end

    subgraph TRANSCRIBE["4 · Transcribe — MATÉRIA-PRIMA (src/transcribe/)"]
        T1["Localiza próximo vídeo com<br/>conteúdo real (pula saudação/pitch)"]
        T2["Baixa áudio do vídeo via Telethon"]
        T3["Whisper (CPU local) transcreve<br/>áudio → texto bruto"]
        T4["Salva 1 arquivo por vídeo em<br/>TRANSCRICOES/&lt;AREA&gt;/CURSO_NN_&lt;nome&gt;/<br/>modulo_real_idxNN.md"]
        T1 --> T2 --> T3 --> T4
        note1["Scripts 3N_*.py processam TODOS os cursos<br/>priorizados de UMA subárea em sequência,<br/>com resume automático (checa se o arquivo<br/>de destino já existe antes de rebaixar).<br/>NÃO comparam conteúdo entre cursos —<br/>isso é a etapa seguinte, manual."]
    end

    subgraph SINTESE["5 · Síntese e deduplicação — TRABALHO MANUAL/ASSISTIDO"]
        Y1["Ler o conteúdo bruto de<br/>TODOS os cursos da subárea"]
        Y2["Identificar onde 2+ cursos<br/>explicam o mesmo conceito"]
        Y3["Fundir em 1 explicação só<br/>(combinar ângulos complementares,<br/>nunca só 'escolher a melhor versão')"]
        Y4["Preservar integralmente o que for<br/>exclusivo de uma única fonte"]
        Y5["TRANSCRICOES/&lt;AREA&gt;/UNIFICADO/<br/>SINTESE_&lt;subarea&gt;.md"]
        Y1 --> Y2 --> Y3 --> Y4 --> Y5
        note2["NÃO é um script. Um script não decide<br/>que 2 explicações são a mesma coisa<br/>reformulada — isso exige entender o<br/>conteúdo. Feito por agente/pessoa lendo<br/>de verdade as transcrições."]
    end

    subgraph GATE["Trava de estudo (regra explícita do usuário)"]
        G1{"Usuário confirmou<br/>que estudou a síntese?"}
        G2["Libera transcrição de mais<br/>cursos/subárea seguinte"]
        G1 -- não --> STOP["Pipeline pausado nessa subárea"]
        G1 -- sim --> G2
    end

    subgraph NOTEBOOK["6 · Notebook de estudo — 1 por subárea (fora deste repo)"]
        N1["PESSOAL/INICIATIVAS/FORMACOES/rebuild_area_notebook.py<br/>&lt;AREA&gt; &lt;SINTESE_arquivo.md&gt; &lt;pasta_destino&gt; &lt;nome_saida&gt;"]
        N2["EXIGE que SINTESE_*.md já exista —<br/>falha e explica se não existir,<br/>não gera nada a partir dos brutos"]
        N3["Converte cada seção ## da<br/>síntese em uma célula markdown"]
        N4["PESSOAL/INICIATIVAS/FORMACOES/&lt;NN_AREA&gt;/<br/>&lt;AREA&gt;_unificado.ipynb<br/>(ÚNICO notebook da subárea)"]
        N1 --> N2 --> N3 --> N4
    end

    AUTH --> SCAN
    SCAN --> CLASSIFY
    CFG -.orienta.-> CLASSIFY
    CFG -.orienta.-> TRANSCRIBE
    CLASSIFY --> TRANSCRIBE
    TRANSCRIBE --> SINTESE
    SINTESE --> GATE
    GATE --> NOTEBOOK
    G2 -.mais cursos/subarea.-> TRANSCRIBE
```

## Etapas em detalhe

### 1. Autenticação Telegram
Todos os scripts que tocam a API do Telegram usam **Telethon**. O padrão é sempre:

```python
load_dotenv()
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"   # SCRIPTS/sessions

async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
    ...
```

- Credenciais (`TELEGRAM_API_ID`, `TELEGRAM_API_HASH`) vêm do `.env` (nunca commitado).
- Na primeira execução de qualquer script, o Telethon pede telefone + código SMS uma vez e
  grava um arquivo `.session` em `SCRIPTS/sessions/`. Execuções seguintes reconectam direto.
- **Múltiplas sessões** (`bit42`, `bit42_scan`, `bit42_grupo`, `bit42_claude`, `bit42_mod1`,
  etc.) existem só para permitir rodar processos em paralelo sem conflito de lock do SQLite —
  todas autenticam a mesma conta.
- Desconexões transitórias do Telethon ("wrong session ID", "network unreachable",
  "connection reset") são comuns em transcrições longas e normalmente se recuperam sozinhas;
  se o processo morrer de vez, o **resume automático** (ver seção 5) evita retrabalho.

### 2. Scan (`SCRIPTS/src/scan/`)
Mapeia o corpus sem baixar nada pesado: lista canais seguidos (`01`), lê índice/mensagens de
um canal (`04`, `05`), faz varreduras direcionadas por assunto (`06`–`09`, `16`, `17`, `20`).
Saída principal: `canais.txt` com id/tipo/nome de cada canal.

### 3. Classify (`SCRIPTS/src/classify/`)
Aplica a taxonomia (`SCRIPTS/docs/taxonomia.md`) a cada canal — categoria primária, subárea,
nível de confiança da classificação. Consolida tudo em
`SCRIPTS/data/canais_classificados.json` (~900 canais), detecta/remove duplicatas, e permite
descartar uma categoria inteira com proteção para classificações de baixa confiança.

### 4. Config — `SCRIPTS/config/areas.yaml`
Fonte de verdade lida tanto pela classificação quanto pela transcrição: define a hierarquia
AREA > SUBAREA > canal (7 áreas top-level desde o split de 2026-08-26: LLM/IA, Estatística,
Linguagens, Análise de Dados, Ciência de Dados, Engenharia de Dados, Computação — mais Cloud,
ainda sem canais mapeados), a ordem de prioridade entre áreas, e a regra que distingue vídeo
de saudação/pitch (descartado) de conteúdo real (transcrito).

### 5. Transcribe (`SCRIPTS/src/transcribe/`) — produz só matéria-prima
Para cada curso priorizado de uma subárea (o Top N alinhado com o Vinicius): baixa o áudio de
cada vídeo com conteúdo real via Telethon, transcreve localmente com **Whisper (CPU)**, salva
um arquivo por vídeo em `TRANSCRICOES/<AREA>/CURSO_NN_<nome>/modulo_real_idxNN.md`.

Os scripts numerados `3N_*.py` (ex: `30_linguagens_sql_top10.py`,
`31_analise_dados_top10.py`) cobrem todos os cursos priorizados de uma subárea numa única
execução, em sequência — cada curso tem um teto de vídeos "reais" (ex: 10) antes de passar
para o próximo. Todos têm **resume automático**: antes de baixar/transcrever um vídeo,
checam se o arquivo de destino já existe — isso permite matar e relançar o processo (comum em
transcrições longas com desconexão) sem perder progresso nem retrabalhar vídeos já feitos.

**O que esta etapa explicitamente NÃO faz**: comparar conteúdo entre cursos, decidir o que é
redundante, ou gerar qualququer `.ipynb`. Ela só produz os `.md` brutos, curso por curso.

### 6. Síntese e deduplicação — a etapa que faz o pipeline valer a pena
Depois que os cursos priorizados de uma subárea (ou um lote suficiente) estão transcritos,
**lê-se o conteúdo bruto de todos eles** e escreve-se uma síntese consolidada em
`TRANSCRICOES/<AREA>/UNIFICADO/SINTESE_<subarea>.md`:

- Onde 2+ cursos cobrem o mesmo conceito, funde-se numa única explicação, combinando os
  ângulos complementares de cada fonte — nunca "escolhe a melhor versão e descarta o resto",
  a menos que seja repetição literal.
- Onde um curso traz conteúdo exclusivo (técnica, exemplo, ferramenta que só ele cobre),
  esse conteúdo é preservado integralmente.
- Cada seção da síntese indica de qual(is) curso(s) veio o conteúdo, como auditoria mínima.

**Isto é trabalho de leitura e reescrita real, não um script.** Não existe automação capaz de
decidir que duas explicações são "a mesma coisa reformulada" — isso exige entender o
conteúdo. É feito por um agente (ou pelo próprio Vinicius) lendo as transcrições de verdade.

*(Um `modulo_NN.md` com concatenação bruta dos cursos pode existir como referência
intermediária de matéria-prima, mas nunca é o arquivo usado para gerar o notebook final — só
o `SINTESE_*.md` é.)*

### Trava de estudo (regra do usuário, não sugestão)
O pipeline **não avança automaticamente** para transcrever mais cursos ou uma subárea nova.
Antes disso, é preciso confirmação explícita de que a síntese unificada atual já foi
estudada. Ver `SCRIPTS/docs/prioridade.md` para o histórico dessa decisão.

### 7. Notebook de estudo (`PESSOAL/INICIATIVAS/FORMACOES/`, fora deste repo)
`PESSOAL/INICIATIVAS/FORMACOES/rebuild_area_notebook.py <AREA> <SINTESE_arquivo.md>
<pasta_destino> <nome_saida>` lê a síntese e gera
`<AREA>_unificado.ipynb` em `PESSOAL/INICIATIVAS/FORMACOES/<NN_AREA>/` — cada seção `## ` do
markdown vira uma célula. **O script exige que o `SINTESE_*.md` já exista**; se não existir,
falha explicitamente em vez de gerar qualquer coisa a partir das transcrições brutas — isso é
proposital, para impedir que a etapa de síntese seja pulada por engano. É esse `.ipynb`
único por subárea que fica disponível para o estudo diário — nunca um `.ipynb` por curso.

## Diretórios envolvidos (resumo)

| Papel | Caminho |
|---|---|
| Credenciais Telegram | `.env` (gitignored) |
| Sessões autenticadas | `SCRIPTS/sessions/*.session` (gitignored) |
| Fonte de verdade da taxonomia | `SCRIPTS/config/areas.yaml` |
| Corpus classificado | `SCRIPTS/data/canais_classificados.json` |
| Scripts (scan/classify/transcribe/utils) | `SCRIPTS/src/` |
| **Matéria-prima**: transcrições brutas por curso | `TRANSCRICOES/<AREA>/CURSO_NN_<nome>/` |
| **Produto intermediário**: síntese deduplicada | `TRANSCRICOES/<AREA>/UNIFICADO/SINTESE_<subarea>.md` |
| Racional de decisões | `SCRIPTS/docs/prioridade.md`, `SCRIPTS/docs/taxonomia.md` |
| **Produto final**: notebook único por subárea | `PESSOAL/INICIATIVAS/FORMACOES/<NN_AREA>/<AREA>_unificado.ipynb` |
| Gerador de notebook (exige síntese pronta) | `PESSOAL/INICIATIVAS/FORMACOES/rebuild_area_notebook.py` |
