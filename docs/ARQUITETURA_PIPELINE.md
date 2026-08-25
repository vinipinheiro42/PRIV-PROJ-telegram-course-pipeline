# Arquitetura do Pipeline — Telegram Course Pipeline

Documento de referência de como o projeto inteiro funciona, ponta a ponta: da autenticação
no Telegram até o notebook de estudo pronto. Complementa `README.md` (setup/comandos) e
`SCRIPTS/docs/prioridade.md` (racional de priorização e decisões).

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

    subgraph TRANSCRIBE["4 · Transcribe — Whisper local + Telethon (src/transcribe/)"]
        T1["Localiza próximo vídeo com<br/>conteúdo real (pula saudação/pitch)"]
        T2["Baixa áudio do vídeo via Telethon"]
        T3["Whisper (CPU local) transcreve<br/>áudio → texto bruto"]
        T4["Salva em<br/>TRANSCRICOES/&lt;AREA&gt;/CURSO_N_&lt;nome&gt;/moduloXX.md"]
        T1 --> T2 --> T3 --> T4
        note1["Scripts 14/15/18/21-27:<br/>cada um cobre 1 curso ou 1 grupo de<br/>canais específico, reaproveitando<br/>o mesmo padrão de download+whisper"]
    end

    subgraph UNIFY["5 · Unificação"]
        U1["Compara módulos equivalentes<br/>entre cursos do mesmo assunto"]
        U2["Soma o que é complementar,<br/>funde o que é duplicado"]
        U3["TRANSCRICOES/&lt;AREA&gt;/UNIFICADO/modulo_NN.md"]
        U1 --> U2 --> U3
    end

    subgraph GATE["Trava de estudo (regra explícita do usuário)"]
        G1{"Usuário confirmou<br/>que estudou o módulo?"}
        G2["Libera transcrição do<br/>próximo módulo (volta pro passo 4)"]
        G1 -- não --> STOP["Pipeline pausado nesse módulo"]
        G1 -- sim --> G2
    end

    subgraph NOTEBOOK["6 · Notebook de estudo (fora deste repo)"]
        N1["PESSOAL/INICIATIVAS/FORMACOES/build_notebooks.py<br/>&lt;AREA&gt; &lt;NN&gt; &lt;pasta_destino&gt; &lt;disciplina&gt;"]
        N2["Lê TRANSCRICOES/&lt;AREA&gt;/UNIFICADO/modulo_NN.md"]
        N3["Converte cada seção ## em uma<br/>célula markdown"]
        N4["PESSOAL/INICIATIVAS/FORMACOES/&lt;NN_AREA&gt;/<br/>MODULO_NN_&lt;disciplina&gt;.ipynb"]
        N1 --> N2 --> N3 --> N4
    end

    AUTH --> SCAN
    SCAN --> CLASSIFY
    CFG -.orienta.-> CLASSIFY
    CFG -.orienta.-> TRANSCRIBE
    CLASSIFY --> TRANSCRIBE
    TRANSCRIBE --> UNIFY
    UNIFY --> GATE
    GATE --> NOTEBOOK
    G2 -.próximo módulo.-> TRANSCRIBE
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
- **Múltiplas sessões** (`bit42`, `bit42_scan`, `bit42_grupo`, `bit42_claude`, etc.) existem
  só para permitir rodar processos em paralelo sem conflito de lock do SQLite — todas
  autenticam a mesma conta.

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
AREA > SUBAREA > canal, a ordem de prioridade entre áreas, e a regra que distingue vídeo de
saudação/pitch (descartado) de conteúdo real (transcrito).

### 5. Transcribe (`SCRIPTS/src/transcribe/`)
Para cada curso/grupo de canais prioritário: baixa o áudio do próximo vídeo com conteúdo real
via Telethon, transcreve localmente com **Whisper (CPU)**, salva em
`TRANSCRICOES/<AREA>/CURSO_N_<nome>/`. Cada script (`14`–`27`) cobre um curso ou grupo
específico, mas segue o mesmo padrão download → whisper → salvar.

### 6. Unificação
Quando todos os cursos do mesmo assunto têm o módulo N transcrito, o conteúdo é comparado
manualmente: o que é complementar é somado, o que é duplicado é fundido (nunca "escolhe uma
versão e descarta o resto" — a menos que seja realmente repetição). Resultado:
`TRANSCRICOES/<AREA>/UNIFICADO/modulo_NN.md`.

### Trava de estudo (regra do usuário, não sugestão)
O pipeline **não avança automaticamente** para o próximo módulo. Antes de transcrever o
módulo N+1 de qualquer curso, é preciso confirmação explícita de que o módulo N unificado já
foi estudado. Ver `SCRIPTS/docs/prioridade.md` para o histórico dessa decisão.

### 7. Notebook de estudo (`PESSOAL/INICIATIVAS/FORMACOES/`, fora deste repo)
Depois de liberado, `PESSOAL/INICIATIVAS/FORMACOES/build_notebooks.py` lê o
`modulo_NN.md` unificado e gera `MODULO_NN_<disciplina>.ipynb`
em `PESSOAL/INICIATIVAS/FORMACOES/<NN_AREA>/` — cada seção `## ` do markdown vira uma célula,
seguindo o mesmo formato usado nos outros notebooks de formação (header com duração/fonte/
objetivo). É esse `.ipynb` que fica disponível para o estudo diário.

## Diretórios envolvidos (resumo)

| Papel | Caminho |
|---|---|
| Credenciais Telegram | `.env` (gitignored) |
| Sessões autenticadas | `SCRIPTS/sessions/*.session` (gitignored) |
| Fonte de verdade da taxonomia | `SCRIPTS/config/areas.yaml` |
| Corpus classificado | `SCRIPTS/data/canais_classificados.json` |
| Scripts (scan/classify/transcribe/utils) | `SCRIPTS/src/` |
| Transcrições brutas + unificadas | `TRANSCRICOES/<AREA>/` |
| Racional de decisões | `SCRIPTS/docs/prioridade.md`, `SCRIPTS/docs/taxonomia.md` |
| Notebooks de estudo (fora do repo) | `PESSOAL/INICIATIVAS/FORMACOES/<NN_AREA>/*.ipynb` |
| Gerador de notebook | `PESSOAL/INICIATIVAS/FORMACOES/build_notebooks.py` |
