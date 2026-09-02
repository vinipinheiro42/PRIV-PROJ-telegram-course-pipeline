# Workflow: transcrever cursos → sintetizar → gerar UM notebook por subárea

Documento de leitura humana do processo. A versão automatizada (o que a Claude segue quando
você pede "transcreve os cursos de X e consolida em ipynb") está em
`PESSOAL/INICIATIVAS/io_schemas/telegram_transcricao_unificacao.yaml`. O fluxograma técnico
completo (scan/classify/auth) está em `docs/ARQUITETURA_PIPELINE.md`.

## O objetivo real (leia isso antes do resto)

O produto final de qualquer subárea (ex: Linguagens/SQL, Análise de Dados) é **um único
`.ipynb`** que consolida todo o conteúdo relevante de todos os cursos priorizados daquela
subárea — não um notebook por curso, não uma concatenação de transcrições brutas coladas em
sequência. Onde 2+ cursos explicam o mesmo conceito, a síntese funde numa explicação só,
combinando os ângulos complementares; onde um curso traz algo exclusivo, isso é preservado
integralmente. A transcrição bruta por curso é só matéria-prima intermediária.

**Isso já derrapou uma vez** (2026-08-27): a primeira versão deste pipeline gerava um
`.ipynb` por curso, e depois disso o processo de "unificação" virou concatenação automática
dos `.md` brutos, um atrás do outro, sem deduplicar nada. Os dois erros foram corrigidos, mas
ficam registrados aqui porque são a armadilha mais fácil de reintroduzir sem querer.

## Como pedir

Basta dizer algo como *"transcreve os cursos de SQL e consolida numa síntese em ipynb"*. A
partir daí o processo abaixo roda — a etapa que **sempre** para pra te perguntar é o passo 0,
e a etapa 3 (síntese) é sempre feita por leitura real do conteúdo, nunca automatizada.

## Passo 0 — Validação (obrigatório, nunca pulado)

Antes de rodar qualquer script, confirmo com você:
1. **Área/subárea** (`SCRIPTS/config/areas.yaml`)
2. **Quais cursos exatos** entram nessa consolidação — nunca assumo "todos os cursos da área"
3. **Subárea nova ou continuação** de uma síntese já em andamento (nesse caso, atualizo a
   síntese existente incorporando os cursos novos, não reescrevo do zero)

Só depois disso o pipeline roda.

## Passo 1 — Scan + Classify (só se necessário)

Se o(s) canal(is) alvo já estiver(em) mapeado(s) em `SCRIPTS/data/canais_classificados.json`,
esse passo é pulado. Caso contrário, rodo `SCRIPTS/src/scan/` e `SCRIPTS/src/classify/` para
mapear e categorizar antes de transcrever.

## Passo 2 — Transcrição (matéria-prima, curso por curso)

Para cada curso validado no passo 0: baixo o áudio de cada vídeo com conteúdo real (pulando
saudação/pitch, conforme regra em `areas.yaml`) e transcrevo com Whisper local. Resultado por
curso: `TRANSCRICOES/<AREA>/CURSO_NN_<nome>/modulo_real_idxNN.md` — um arquivo por vídeo.

Essa etapa é só download + transcrição, sem nenhuma comparação entre cursos ainda. Os scripts
que fazem isso (`SCRIPTS/src/transcribe/3N_*.py`) processam os cursos de uma subárea em
sequência, retomando de onde pararam se o processo morrer (checam se o arquivo já existe
antes de baixar de novo) — mas eles nunca leem o conteúdo de dois cursos ao mesmo tempo para
comparar. Essa comparação é a próxima etapa, e é manual.

## Passo 3 — Síntese e deduplicação (a etapa que importa de verdade)

Depois que os cursos priorizados da subárea (ou um lote deles) estão transcritos, **leio o
conteúdo bruto de todos eles** e escrevo uma síntese consolidada:

- Onde 2+ cursos explicam o mesmo conceito (ex: "o que é um banco de dados", "o que é
  SELECT"), fundo numa única explicação — combinando os ângulos complementares de cada fonte,
  nunca simplesmente escolhendo "a melhor versão" e descartando o resto (a menos que seja
  repetição literal do mesmo conteúdo).
- Onde um curso traz algo que os outros não cobrem (uma técnica específica, um exemplo único,
  uma ferramenta diferente), preservo integralmente.
- Cada seção da síntese indica de qual(is) curso(s) veio o conteúdo — é a auditoria mínima de
  que a fusão foi feita com base real, não inventada.

Isso é trabalho de leitura e reescrita, não um script — nenhuma automação decide sozinha que
duas explicações são "a mesma coisa reformulada". Resultado:
`TRANSCRICOES/<AREA>/UNIFICADO/SINTESE_<subarea>.md`.

*(Opcionalmente, pode existir também um `modulo_NN.md` com a concatenação bruta dos cursos,
só como referência de matéria-prima para quem for sintetizar depois — esse arquivo nunca é
usado para gerar o notebook final, só o `SINTESE_*.md` é.)*

**Obrigatório desde 2026-08-28 — formato de aula-documentação:** a síntese deduplicada não é
mais só texto corrido. Cada tópico precisa seguir o template fixo documentado em
`docs/PADRAO_AULA_DOCUMENTACAO.md`: índice numerado (`##.1`, `##.1.1`...), e para cada
subtópico um bloco `[CONTEÚDO TEÓRICO]` com fonte citada, `[ANALOGIA]`, e 15 exemplos (5
básico/5 intermediário/5 avançado). Ao final da aula, um mini projeto com dataset/ferramenta
real (link verificável) e um fluxograma + mapa mental em Mermaid. "Gerar o notebook final"
significa aplicar essa estrutura antes de rodar `rebuild_area_notebook.py` — não só
sintetizar/deduplicar texto. Isso foi definido depois de um gap pedagógico real encontrado na
Seção 11 do notebook de SQL (pulava de fundamentos direto pra `GROUP BY`, sem nunca ensinar
`SELECT`/`WHERE`/`ORDER BY`/`LIMIT`) — o índice numerado existe justamente para tornar esse
tipo de lacuna impossível de passar despercebida.

## Passo 4 — Trava de estudo

Antes de liberar a transcrição de mais cursos ou de uma nova subárea, pergunto se você já
estudou a síntese unificada atual. Isso vale mesmo que você não peça explicitamente — é regra
fixa, não sugestão.

## Passo 5 — Notebook (um único por subárea)

Rodo `PESSOAL/INICIATIVAS/FORMACOES/rebuild_area_notebook.py <AREA> <SINTESE_arquivo.md>
<pasta_destino> <nome_saida>`, que **exige** que o `SINTESE_*.md` já exista — se não existir,
o script falha e explica que a síntese precisa ser feita primeiro, em vez de gerar qualquer
coisa a partir dos brutos. Resultado: `PESSOAL/INICIATIVAS/FORMACOES/<NN_AREA>/
<AREA>_unificado.ipynb` — cada seção `##` da síntese vira uma célula markdown. **Um único
notebook por subárea**, nunca um por curso.

## Passo 6 — Commit

Commito as mudanças no repo `v1ni42/telegram-course-pipeline`. Push para o GitHub só acontece
se você confirmar (mesma regra de qualquer operação git que toque o remoto).
