# telegram-course-pipeline — contexto para o Claude Code

Pipeline pessoal para transcrever ~900 canais de cursos do Telegram e transformá-los em
material de estudo estruturado (`.md` por vídeo → unificação por assunto → `.ipynb`).

**Fonte de verdade do estado atual:** `BRIEFING_TELEGRAM.md` na raiz do repo.
Leia-o antes de qualquer ação — ele é o ponto de retomada oficial e contém as decisões
tomadas session a session. Não aja baseado em suposições sobre o que "provavelmente" terminou.

---

## Fluxo canônico (pós-realinhamento 02/09/2026)

```
34_ementa_subarea.py <area> <subarea>   → ementas por curso
35_mapa_modulos.py <subarea> --modulos N,N,N   → MAPA_MODULOS_<subarea>.yaml
36_transcrever_modulos.py <subarea>     → .md por vídeo (idempotente — pula o que já existe)
```

Sempre rodar a partir da raiz do repo. Os paths internos resolvem via `Path(__file__).parents`.

**Triagem doc-vs-transcrição (obrigatória antes de qualquer Whisper):**
Classificar cada módulo em DOC / TRANSCREVER / MISTO logo após `35_mapa_modulos.py`.
Regras completas em `SCRIPTS/docs/prioridade.md` (seção "Triagem doc-vs-transcrição").
Na dúvida: transcreve. Exemplo aplicado: SQL módulo 12 → DOC (Elmasri & Navathe como fonte).

---

## Regras críticas — nunca violar

### 1. Sessão Telethon única
Só existe `bit42_mod1`. **Nunca rodar dois scripts de Telegram ao mesmo tempo.**
O SQLite da sessão trava e gera `wrong session ID`. Checar antes de qualquer run:

```powershell
tasklist /FI "IMAGENAME eq python*"
```

### 2. Nunca retomar automaticamente
Se um job parar (crash, `wrong session ID`, MemoryError do MTProto), o usuário decide se e
quando relançar. Nenhum cron, nenhum retry automático — decisão explícita do Luiz.

### 3. Checklist de energia antes de run longo

```powershell
# Desligar suspensão ao fechar tampa (0 = nada)
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 0
powercfg /setactive SCHEME_CURRENT
powercfg /query SCHEME_CURRENT SUB_BUTTONS LIDACTION   # confirmar: 0x00000000

# Desligar standby (já deve estar em 0, mas conferir)
powercfg /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE   # Índice CA deve ser 0x00000000

# Verificar nenhum outro script Telegram ativo
tasklist /FI "IMAGENAME eq python*"
```

Restaurar após o run:
```powershell
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 1
powercfg /setactive SCHEME_CURRENT
powercfg /change standby-timeout-ac 10
```

> **Por quê:** em 02/09/2026 a máquina entrou em standby (10min AC) no meio de um job de
> transcrição, derrubou a sessão Telethon e 10h49 foram gastos num único vídeo sem produzir
> nada. `36_transcrever_modulos.py` já tem anti-suspensão via `SetThreadExecutionState`, mas
> a proteção de tampa (LIDACTION) é separada e precisa ser feita manualmente.

### 4. Rodar destacado (não como background do Claude)

```powershell
# Correto — processo sobrevive ao término da sessão Claude
Start-Process python -ArgumentList "SCRIPTS/src/transcribe/36_transcrever_modulos.py sql" -RedirectStandardOutput logs/run.out -RedirectStandardError logs/run.err -NoNewWindow

# Errado — o background do Claude foi morto em 02/09 no meio do job
```

### 5. Idioma do Whisper — nunca global

`IDIOMA_CURSO` no `36_transcrever_modulos.py` mapeia sigla → idioma. Cursos ausentes do dict
usam `None` (autodetecção — é o seguro). **Nunca forçar `language="pt"` globalmente:**
metade dos cursos SQL é em inglês; forçar PT sobre áudio EN produz transcrição pior que nada
(loop `"o que é do que é..."`). Ao abrir curso/subárea nova: confirmar idioma do áudio antes
de cadastrar no dict.

### 6. Trava de estudo
Nunca avançar a janela de módulos sem o usuário confirmar que estudou o módulo atual.
A janela existe para garantir estudo antes de acúmulo. Avançar sem confirmação quebra o
contrato do projeto.

### 7. Git — conta pessoal obrigatória

```bash
gh auth switch --hostname github.com --user v1ni42
# Depois: git push
```

Autoria local já está configurada (`v1ni42 <lva.pinheiro@outlook.com>`). Nunca push com
conta corporativa — o histórico antigo já foi reescrito uma vez por esse motivo (02/09/2026).

---

## Diagnóstico — primeiros comandos ao retomar

```powershell
# 1. Algum processo de transcrição ativo?
tasklist /FI "IMAGENAME eq python*"

# 2. Contagem real de .md por subárea
(Get-ChildItem -Recurse TRANSCRICOES/LINGUAGENS/SQL -Filter "*.md").Count
(Get-ChildItem -Recurse TRANSCRICOES/LINGUAGENS/EXCEL -Filter "*.md").Count

# 3. Último log de SQL (run mais recente)
Get-ChildItem SCRIPTS/scratch/logs -Filter "*.out" | Sort-Object LastWriteTime -Descending | Select-Object -First 3
```

Depois de rodar esses 3 comandos, compare com os números em `BRIEFING_TELEGRAM.md` antes de
responder qualquer coisa. O estado real está no disco, não no briefing.

---

## Estrutura

```
BRIEFING_TELEGRAM.md          ← fonte de verdade do estado atual (leia primeiro)
SCRIPTS/
  config/areas.yaml            ← AREA > SUBAREA > canais, prioridades, regras
  data/canais_classificados.json  ← corpus de ~900 canais classificados
  docs/
    prioridade.md              ← fila de prioridade + triagem doc-vs-transcrição
    taxonomia.md               ← categorias do corpus
  src/
    scan/
      34_ementa_subarea.py    ← step 1: lê títulos de vídeos sem baixar nada
      35_mapa_modulos.py      ← step 2: resolve grade → (canal_id, msg_id)
    transcribe/
      36_transcrever_modulos.py  ← step 3: Telethon + Whisper, idempotente
    utils/
      33_telegram_healthcheck.py ← diagnóstico (tem falso positivo documentado — ver BRIEFING)
  sessions/                   ← .session gitignored (nunca commitar)
  scratch/logs/               ← logs de runtime gitignored
docs/
  ARQUITETURA_PIPELINE.md     ← fluxo ponta a ponta
  WORKFLOW_UNIFICACAO.md      ← como unificar + gerar notebook
  prioridade.md               ← triagem doc-vs-transcrição (regras completas)
TRANSCRICOES/                 ← versionado no repo (decisão explícita do Luiz)
  LINGUAGENS/
    SQL/CURSO_SQL_NN_*/       ← pipeline novo
    EXCEL/CURSO_EXCEL_NN_*/   ← pipeline novo
    UNIFICADO/
      GRADE_sql.md            ← grade pedagógica aprovada
      GRADE_excel.md
      MAPA_MODULOS_sql.yaml   ← (canal_id, msg_id) por módulo
      MAPA_MODULOS_excel.yaml
  ANALISE_DADOS/              ← legado top-10
  CLAUDE/                     ← legado, sem ementa
  ...
```

---

## Setup em máquina nova

```bash
git clone https://github.com/v1ni42/telegram-course-pipeline
cd telegram-course-pipeline
pip install -r requirements.txt
cp .env.example .env
# Preencher TELEGRAM_API_ID e TELEGRAM_API_HASH no .env
```

**Primeira execução com Telethon:** pede login interativo (código SMS). Gera `.session` em
`SCRIPTS/sessions/` — gitignored, nunca commitar.

---

## Estado atual (atualizar no BRIEFING_TELEGRAM.md, não aqui)

Este arquivo descreve o projeto. O estado da última sessão (o que estava rodando, onde parou,
próximos passos) está em `BRIEFING_TELEGRAM.md`. Não duplicar estado aqui.
