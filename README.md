# telegram-course-pipeline

Pipeline pessoal para transformar ~900 canais de cursos do Telegram em material de estudo
estruturado: escaneamento → classificação (AREA > SUBAREA > CURSO) → transcrição incremental
(Whisper local, CPU) → unificação de conteúdo por assunto.

Contexto completo do raciocínio de priorização, taxonomia e decisões está em `docs/`.

## Estrutura

```
config/
  areas.yaml          # fonte de verdade: AREA > SUBAREA > canais, prioridades, regras de transcricao
data/
  canais_classificados.json  # base classificada do corpus (~900 canais)
docs/
  taxonomia.md        # taxonomia de categorias do corpus
  prioridade.md        # ordem de prioridade + decisões e observações do processo
src/
  scan/       # scripts de escaneamento (listar canais, contar videos, ler ementa sem baixar)
  classify/   # scripts de classificação/dedupe do corpus
  transcribe/ # scripts de transcrição (Whisper + Telethon)
  utils/      # scripts de orquestração (fila, monitor)
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # preencher TELEGRAM_API_ID e TELEGRAM_API_HASH
```

Primeira execução de qualquer script Telethon pede login interativo (código SMS) e gera um
arquivo `.session` em `sessions/` — nunca commitar (`.gitignore` já cobre a pasta inteira).
Vários scripts usam sessões separadas (`bit42_grupo`, `bit42_scan`, etc.) só para permitir
rodar processos em paralelo sem conflito de lock do SQLite — todas são a mesma conta.

**Sempre rodar os scripts a partir da raiz do repo**, mesmo estando em `src/transcribe/`:

```bash
python src/transcribe/22_modulo1_grupo.py
```

## Fluxo de transcrição (ver `docs/prioridade.md` para o racional completo)

1. Transcrever o próximo vídeo com conteúdo real de todos os cursos do mesmo assunto
   (vídeo de saudação/pitch sem ensino não conta — ver regra em `config/areas.yaml`).
2. Unificar: melhor explicação + exemplos que não se repetem entre os cursos.
3. Estudar o módulo unificado antes de avançar.
4. Se os cursos estão desalinhados em numeração de módulo, ao alcançar o tópico equivalente
   em outro curso, somar ao que já foi unificado em vez de tratar como módulo novo.

## Ordem de prioridade das áreas

1. **LLM / IA** — ganho imediato no trabalho atual
2. **Análise de Dados + Linguagens (SQL/Python)** — pré-requisito para criar conteúdo de dados
3. **Ciência de Dados** — técnicas avançadas depois de dominar análise ponta a ponta
4. **Engenharia de Dados + Conteúdos de nicho** — bagagem extra, roda em paralelo
5. **Computação** — conquista pessoal, só com maturidade em Dados/IA consolidada

## Saída

Transcrições finais (unificadas por curso/módulo) ficam fora deste repo, em
`PESSOAL/TRANSCRICAO/<NOME_CURSO>/` — são material de estudo pessoal, não código.
