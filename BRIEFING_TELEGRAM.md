# BRIEFING TELEGRAM — estado atual do pipeline

> **Documento vivo.** É o ponto de entrada do gatilho **"briefing telegram"**.
> Última atualização: **2026-09-02 22:05**.
> O arquivo `BRIEFING_TELEGRAM_2026-08-31.md` é histórico congelado — não usar como estado atual.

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

**Etapa 1.5 — unificar os módulos 1, 2 e 3** num `.ipynb`, seguindo o contrato:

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

Sessão longa, com realinhamento de contrato + Fase 0 completa. O registro detalhado está em `SCRIPTS/docs/prioridade.md` (seção "Realinhamento 2026-09-02"). Resumo:

1. **"Top 10 cursos" eliminado.** Unidade de trabalho = **subárea × módulo**, sem cap.
2. **A grade vem das ementas, não das transcrições** (etapa 4.5). Ler títulos antes de qualquer Whisper.
3. **Janela deslizante de 3 módulos** substitui a trava de estudo — nunca ficar bloqueado esperando unificação.
4. **O `.ipynb` é documento vivo** com 5 origens (curso, repo GitHub, artigo, doc oficial, gap-fill) → **procedência por subtópico virou obrigatória**, marcador + origem sempre juntos.
5. **Fase 0:** mapeamento de 207/207 canais técnicos (era 72). `llm_ia` subiu de 8 → 3; `ia_maths` em standby (o corpus não alimenta); GCP sem cobertura nenhuma.
6. **Tiers do corpus inteiro:** 921/921 canais alocados. Tier 1 (207) em execução; tier 4 (85, hobby) fora do processo; idiomas (29) excluídos.

### Fila depois de Excel

`ordem_execucao_fase1` em `areas.yaml`: **Excel → SQL → Python → Go**.

| Subárea | Cursos ativos | Estado |
|---|---|---|
| excel | 3 (+1 descartado) | ementa ✅ · avaliação ✅ · grade ✅ · transcrição módulos 1-3 em curso |
| sql | 7 | 5 cursos com 10 módulos, 2 com só o módulo 1. **Ementa ainda não gerada** |
| python | 6 | todos com só o módulo 1. **Ementa ainda não gerada** |
| go | 7 | nada transcrito (Fase 0 subiu de 2 para 7 candidatos) |

Para começar SQL, o comando é:
```bash
python src/scan/34_ementa_subarea.py linguagens sql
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
