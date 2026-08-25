# Workflow: transcrever cursos → unificar → gerar notebook

Documento de leitura humana do processo. A versão automatizada (o que a Claude segue quando
você pede "transcreve X e transforma em ipynb unificado") está em
`PESSOAL/INICIATIVAS/io_schemas/telegram_transcricao_unificacao.yaml`. O fluxograma técnico
completo (scan/classify/auth) está em `docs/ARQUITETURA_PIPELINE.md`.

## Como pedir

Basta dizer algo como *"transcreve os cursos de SQL e unifica o módulo 3 em ipynb"*. A partir
daí o processo abaixo roda sozinho — a única etapa que **sempre** para pra te perguntar é o
passo 0.

## Passo 0 — Validação (obrigatório, nunca pulado)

Antes de rodar qualquer script, confirmo com você:
1. **Área/subárea** (`SCRIPTS/config/areas.yaml`)
2. **Quais cursos exatos** entram nessa unificação — nunca assumo "todos os cursos da área"
3. **Módulo novo ou continuação** de um já em andamento

Só depois disso o pipeline roda.

## Passo 1 — Scan + Classify (só se necessário)

Se o(s) canal(is) alvo já estiver(em) mapeado(s) em `SCRIPTS/data/canais_classificados.json`,
esse passo é pulado. Caso contrário, rodo `SCRIPTS/src/scan/` e `SCRIPTS/src/classify/` para
mapear e categorizar antes de transcrever.

## Passo 2 — Transcrição

Para cada curso validado no passo 0: baixo o áudio do próximo vídeo com conteúdo real
(pulando saudação/pitch, conforme regra em `areas.yaml`) e transcrevo com Whisper local.
Resultado por curso: `TRANSCRICOES/<AREA>/CURSO_N_<nome>/moduloXX.md`.

## Passo 3 — Unificação

Comparo os módulos equivalentes entre os cursos validados: o que é complementar é somado, o
que é duplicado é fundido — nunca escolho "a melhor versão" e descarto o resto, a menos que
seja repetição real. Resultado: `TRANSCRICOES/<AREA>/UNIFICADO/modulo_NN.md`.

## Passo 4 — Trava de estudo

Antes de liberar o módulo seguinte de qualquer curso, pergunto se você já estudou o módulo
unificado atual. Isso vale mesmo que você não peça explicitamente — é regra fixa, não sugestão.

## Passo 5 — Notebook

Rodo `PESSOAL/INICIATIVAS/FORMACOES/build_notebooks.py <AREA> <NN> <pasta_destino>
<disciplina>`, que lê o `.md` unificado e gera
`PESSOAL/INICIATIVAS/FORMACOES/<NN_AREA>/MODULO_NN_<disciplina>.ipynb` — cada seção `##` vira
uma célula markdown, no mesmo formato dos outros notebooks de formação.

## Passo 6 — Commit

Commito as mudanças no repo `v1ni42/telegram-course-pipeline`. Push para o GitHub só acontece
se você confirmar (mesma regra de qualquer operação git que toque o remoto).
