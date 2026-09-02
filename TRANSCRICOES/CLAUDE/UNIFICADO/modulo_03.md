# Claude — Módulo 03 Unificado: Skills

> Unificação de 6 cursos (todos os 6 do grupo `claude_especifico` cobrem Skills —
> o Master Class inicialmente parecia não cobrir o tema, mas um scan mais profundo
> (além do vídeo 30) achou "Defining Claude Skills" em idx35 e "Creating a Deck
> Using Skills" em idx36). Sobreposição real entre Claudepro e Mestre do Claude
> (como criar uma skill do zero) e entre Claude Academy/Impressionador (o que é
> uma skill) — tratado como reforço complementar, não duplicação a descartar.

**Fontes:**
- Claude Academy — idx04 "+500 Skills prontas (plataforma bônus)"
- Claude Impressionador — idx19 "O que são Skills no Claude"
- Elite da IA — idx15 "Instalando Skills e Plugins (via `/plugins`)"
- Mestre do Claude — idx06 "Como criar suas próprias Skills"
- Claudepro — idx15 "Intro Skills (skill vs. plugin)" + idx16 "Como criar Skills do zero"
- The Claude Master Class (inglês) — idx35 "Defining Claude Skills" + idx36 "Creating a Deck Using Skills (skills automáticas pré-instaladas)"

---

## 1. O que é uma Skill (fontes: Claude Impressionador, Master Class, Claudepro)

Uma **Skill** é, na prática, uma **pasta com instruções, scripts e recursos** que o
Claude pode carregar para executar uma tarefa específica com mais qualidade e
consistência do que pediria "na mão" a cada conversa. Definição técnica (Master Class,
literatura oficial da Anthropic): "agent skills" — pastas de scripts de instrução e
recursos que:

1. **Carregam dinamicamente** — você pode nem saber que uma skill foi acionada. Ex.: pedir
   "me ajuda a criar um PowerPoint" já dispara a skill de PowerPoint sozinha.
2. Estão disponíveis como **feature em preview** (ainda não é recurso de produção
   estável) e só para planos **Pro, Max e Team** — não está no plano gratuito.
3. Algumas vêm **pré-instaladas** com o Claude (ex.: brand guidelines, PowerPoint) e são
   chamadas automaticamente pelo modelo quando o pedido do usuário sugere que são
   relevantes — sem precisar nomear a skill explicitamente.

Onde encontrar: Configurações → Capacidades → Skills (mostrado como "Preview" na interface).

## 2. Skill vs. Plugin — a diferença (fonte: Claudepro)

- **Skill** = uma tarefa única e específica (analogia: uma receita de risoto).
- **Plugin** = um conjunto de skills — uma função de trabalho inteira, não uma tarefa isolada.
Essa distinção importa para organizar automações: uma skill resolve um passo, um plugin
resolve um fluxo de trabalho completo.

## 3. Instalando Skills e Plugins na prática (fonte: Elite da IA)

No Claude Code, o comando é `/plugins`. Navegação: seta para baixo para mover entre
itens, seta para o lado para ver o que já está instalado / marketplaces / erros, seta
para cima dentro da busca para repetir o último comando enviado. É possível instalar um
plugin só para o repositório atual ou para todos os colaboradores dele.

Plugins citados como exemplo prático nessa aula: **front-end design** (apoio para
gerar interfaces), **superpowers** (brainstorming, planos de desenvolvimento e escrita —
descrito como "extremamente necessário"), **context set** (agrega documentação de
referência). Recomendação: instalar plugins de uso recorrente uma vez só, não por projeto.

## 4. Skills prontas — biblioteca de +500/800 skills (fonte: Claude Academy)

Bônus do curso: acesso a uma plataforma com mais de 500 (hoje ~800, atualizada
continuamente) skills prontas por tema — copy/marketing, financeiro, jurídico, carreira,
automação, produto, design. Fluxo de uso:
1. Escolher o tema → escolher a skill específica (ex.: "Copy para Facebook e Instagram Ads").
2. Ler o objetivo e quando usar (cada skill tem instruções de uso e um prompt-modelo para copiar).
3. Baixar o arquivo da skill (`.md`) → no Claude: Configurações → Capacidades → Habilidades →
   "Criar habilidade" / "Fazer upload" → selecionar o arquivo baixado.
4. Usar no chat: clicar no "+" e selecionar a habilidade, ou digitar `/` para listar as
   skills carregadas. Dá para combinar mais de uma skill na mesma conversa.
Resultado prático demonstrado: ao usar a skill de copy para ads, o Claude já aplica
regras implícitas do nicho (ex.: não prometer demais para não ser derrubado por políticas
do Facebook) sem precisar reexplicar isso a cada prompt — a skill "profissionaliza" o
comportamento padrão do modelo para aquele domínio.
Também citado: opção de pedir skills **personalizadas** (responder um formulário sobre o
negócio/necessidade e receber skills sob medida em até 24h).

## 5. Como criar uma Skill do zero (fontes: Mestre do Claude, Claudepro)

Roteiro convergente dos dois cursos que ensinam a criação:

1. **Mapear a tarefa repetitiva** — algo que você faz manualmente e sempre do mesmo jeito
   (ex.: filtrar e-mails importantes, gerar posts, resumir pesquisas). Regra geral: se é
   replicável/repetitivo, vale virar skill.
2. **Pedir ao próprio Claude para criar a skill**, descrevendo em texto natural (não é
   código): o objetivo, o resultado esperado com exemplos reais, e o processo que você
   normalmente segue para decidir/executar a tarefa (critérios de qualidade, exceções).
3. O Claude pode fazer perguntas de esclarecimento antes de gerar a skill (ex.: "como você
   define o que é um e-mail importante?").
4. **O output é um documento de texto em Markdown** (`.md`, formato YAML/front-matter +
   instruções) — não é preciso saber programar. Esse arquivo pode ser salvo direto como
   habilidade no Claude (Gerenciar → Salvar habilidade) ou usado dentro de um Project.
5. Cuidado explícito com **segurança de chaves de API** quando a skill envolve integração
   (ex.: Gmail) — usar variáveis de ambiente/arquivo `.env`, nunca deixar a chave exposta
   no texto da skill.
6. Skills podem ser **refinadas iterativamente** — pedir ajustes depois de ver o resultado
   (ex.: corrigir o destinatário de um e-mail de resumo gerado errado).

## 6. Skills automáticas em ação — exemplo real (fonte: Master Class)

Demonstração com "extended thinking" ativado (mostra o raciocínio do modelo): ao pedir
"crie uma apresentação (deck) com as cores e logo da minha marca", o Claude identifica
sozinho, pelo processo de pensamento visível, que precisa consultar duas skills
pré-instaladas — a de **brand guidelines** (por causa de "cores e logo") e a de
**PowerPoint** (por causa de "deck/apresentação") — e as aciona sem que o usuário as
tenha nomeado. Confirma na prática o conceito de carregamento dinâmico do item 1: skills
pré-instaladas ficam disponíveis em Configurações → Capacidades → Skills, mas só
aparecem "ativadas" quando o contexto do pedido as torna relevantes.
