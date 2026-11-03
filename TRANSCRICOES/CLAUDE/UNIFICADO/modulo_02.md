# Claude — Módulo 02 Unificado: Fundamentos, Conta e Configuração

> Unificação de 6 cursos do grupo `claude_especifico`. Cada curso cobre uma faceta
> complementar do setup/fundamentos — soma, não escolha de "melhor versão". Sobreposição
> real só em "planos e preços" (3 cursos) e "o que é LLM/token" (2 cursos), tratada
> como reforço, não duplicação a descartar.

**Fontes:**
- Claude Academy — idx02 "O ecossistema Claude (Chat/Code/Cowork/Agentes)" + idx03 "Setup, conta, planos"
- Claude Impressionador — idx04 "Planos e créditos" + idx06 "Essência do Claude Chat (fluxo entrada→processamento→saída)"
- Elite da IA — idx02 "Módulo de glossário (por que fundamentos importam)" + idx09 "O que é prompt (user/system/output)" + idx10 "O que é LLM"
- Mestre do Claude — idx04 "Como a IA realmente funciona (forças e limitações)"
- Claudepro — idx09 "Download do Claude Desktop + planos" + idx10 "Chat vs Cowork vs Code"
- The Claude Master Class (inglês) — idx03 "Sign up" + idx04 "Tokens" + idx05 "Pricing" + idx06 "Project do curso" + idx07 "O que é um modelo de ML/LLM"

---

## 1. O ecossistema Claude — as 4 frentes (fonte: Claude Academy)

O Claude não é uma ferramenta única, é um conjunto de frentes com propósitos diferentes:

| Frente | Para que serve | Quando usar |
|---|---|---|
| **Claude Chat** | Porta de entrada no navegador (claude.ai) | Escrita, análise, pesquisa, brainstorm, respostas rápidas, resumos — tarefas simples do dia a dia |
| **Claude Code** | Instalado no computador, lê/edita/executa código no projeto real via terminal | Desenvolvimento de software, bugs, refatoração, automação, PROJETOS técnicos complexos |
| **Claude Cowork** (Projects com memória) | Projetos com memória e instruções persistentes, calibrado para um contexto fixo | Projetos longos, times, contexto compartilhado, documentação — define as regras uma vez e o Claude segue em todas as conversas do projeto |
| **Agentes (autônomos)** | Executam tarefas complexas sem supervisão humana, chamados por código | Pipelines, automação em volume, integração entre sistemas — ex.: um agente que lê e-mails, classifica leads e atualiza o CRM sozinho |

Regra geral: complexidade cresce da esquerda para a direita (Chat → Cowork → Code → Agentes).

## 2. Criando conta, escolhendo plano e primeiro setup (fontes: Claude Academy, Claude Impressionador, Claudepro, Master Class)

**Conta**: criar em claude.ai (e-mail, Google ou Apple) ou via anthropic.com → "Try Claude". Gratuito para começar.

**Planos** (convergência dos 4 cursos que tratam do tema):
- **Free** — suficiente para explorar Claude Chat: gerar texto, conversar, criar prompts, analisar imagens/documentos. Não dá acesso a Cowork nem Claude Code.
- **Pro** (~US$20/mês, ou ~R$110/mês na cobrança BR mensal / ~R$92/mês anual) — obrigatório para usar Claude Code e Cowork. Mais poder de processamento e acesso a modelos mais avançados.
- **Max** (~US$100–200/mês, ~R$550/mês) — uso prioritário, modelos mais poderosos, muito mais créditos. Só compensa para volume de processamento alto/uso profissional intensivo — migrar do Pro para o Max precisa fazer sentido financeiro, não é padrão.
- Existem também planos Team/Enterprise (fora do escopo de uso individual) e integração Microsoft 365 nesses planos superiores (nos individuais só há integração Google Workspace).

**Claude Code**: exige plano Pro ou superior + Node.js 18+. Instala via terminal (`claude`), tem 3 modos de permissão: aprovação automática de tudo, modo leitura-apenas (planeja mas não executa), e um meio-termo recomendado (Alt-Accept ou modo normal — qualquer alteração exige revisão e aprovação). Erros comuns no primeiro dia: comando não encontrado (reabrir o terminal resolve), browser não abre no login (copiar a URL do terminal e colar no navegador), Claude Code "não funciona" (geralmente é plano Free — precisa upgrade para Pro).

**Claude Desktop**: baixar em claude.com/download. Login com a mesma conta usada no navegador.

**Project do curso** (Master Class): criar um Project dedicado no Claude para o curso, subir nele todo material/arquivo de cada aula — vira uma base de contexto persistente para consultar depois.

## 3. Tokens, preços e modelos (fontes: Claude Impressionador, Master Class)

- **Token** = unidade fundamental de processamento de linguagem — pedaços de caracteres, não palavras inteiras (ex.: "understanding" pode virar "understand" + "i" + "ng"). Toda interação — mensagens enviadas, respostas do Claude, arquivos, contexto — é tokenizada. Contam tanto os tokens de entrada (o que você envia) quanto de saída (o que o Claude escreve).
- Cada plano tem um limite de tokens por período (rolling window); ao bater no limite, é preciso esperar o reset.
- **Modelos disponíveis** (família Claude): 
  - **Haiku** — rápido e barato, ideal para tarefas simples.
  - **Sonnet** — intermediário, equilíbrio entre velocidade e qualidade, bom para uso diário.
  - **Opus** — mais avançado, mais caro e mais lento, raciocínio mais profundo, mais contexto.
  Escolher o modelo é decidir quanto poder de processamento (e quanto custo) a tarefa realmente precisa — não faz sentido usar Opus para algo trivial, nem Haiku para análise profunda.

## 4. A essência do Claude Chat — como ele processa uma pergunta (fonte: Claude Impressionador)

Fluxo de qualquer interação: **entrada → processamento → saída**.
1. **Entrada**: o usuário envia uma tarefa/pergunta — quanto melhor contextualizada, melhor a resposta.
2. **Processamento** (3 etapas internas): análise semântica do texto recebido → seleção de informações relevantes e estruturação da resposta → validação de coerência e qualidade antes de entregar.
3. **Saída**: resposta formatada, clara, objetiva — abre espaço para feedback e um novo ciclo (refinar, pedir ajuste).

## 5. Prompt: user prompt, system prompt, output (fonte: Elite da IA)

- **User prompt** = a entrada/input — o que o usuário (ou, num agente, o cliente) está perguntando ou enviando.
- **System prompt** = a instrução sobre o que fazer com essa entrada — as regras, o comportamento esperado, o papel que o modelo deve assumir.
- **Output** = a saída — o resultado gerado a partir do input + a instrução do system prompt.
- Como o modelo tem bilhões de parâmetros e responderia de infinitas formas possíveis, o prompt existe justamente para reduzir esse espaço de possibilidades ao que você realmente quer.

## 6. O que é uma LLM e como ela "pensa" (fontes: Elite da IA, Mestre do Claude, Claude Academy, Master Class)

- **LLM = Large Language Model.** Treinada durante anos lendo grandes volumes de texto da internet, aprendeu padrões de linguagem (começou em inglês, hoje cobre 60+ idiomas). Não "pensa" como humano — não tem consciência nem opinião própria.
- **Mecanismo central: previsão do próximo token mais provável**, dado tudo que veio antes (geração em cascata, sem rascunho interno). Em escala de bilhões de exemplos, essa previsão produz respostas coerentes — mas é fundamentalmente um sistema de padrões, não de raciocínio consciente.
- **Janela de contexto**: o modelo lê tudo de uma vez (não processa cronologicamente a conversa) e não tem memória entre conversas — cada nova conversa começa do zero. O que ele "vê": system prompt + histórico da conversa atual + o prompt enviado agora.
- **Onde ela erra**: perguntas com pouca cobertura na internet (ex.: FERRAMENTAS de nicho como N8N) geram respostas ruins/alucinadas, porque o modelo tem menos exemplos de treino para prever bem. Sempre validar fatos, datas e números específicos.
- **Onde a IA é fraca em geral** (fonte: Mestre do Claude): não conhece seu contexto pessoal/de negócio, não tem memória de longo prazo (só a janela de contexto do prompt atual), não tem experiência prática real, não tem "senso" humano de qualidade/estética. Sem contexto explícito, a resposta tende à média genérica da internet — não ao que você especificamente precisa. É por isso que **dar contexto rico e instruções diretas** é o que separa um resultado mediano de um específico e útil.
- **Machine Learning na hierarquia da IA** (fonte: Master Class): IA (capacidade geral) → Machine Learning (busca de padrões em dados) → dentro de ML existem modelos tradicionais e redes neurais artificiais → LLM é um tipo especializado de rede neural focado em linguagem natural. Exemplos de LLM: Claude, ChatGPT, Gemini. A Anthropic tem vários modelos (Sonnet, Opus, entre outros) com propósitos diferentes.

## 7. Chat vs. Cowork vs. Code — quando usar cada modo (fonte: Claudepro)

- **Chat**: modo conversacional puro — pergunta, recebe resposta em texto. Não automatiza tarefas "braçais".
- **Cowork**: ferramenta de *ação*, não só de resposta. Pode navegar pastas do computador, reorganizar arquivos, criar documentos e colocá-los em pastas, conectar com apps externos (Gmail, etc.) e executar automações de múltiplos passos a partir de um único comando — ex.: pedir para organizar a pasta Downloads em subpastas por tipo de arquivo, e o Claude planeja, cria um script e executa sozinho, mostrando o processo em tempo real.
- **Code**: o "Claude Code" propriamente dito — para desenvolvimento técnico.

## 8. Conectores e download do Claude Desktop (fonte: Claudepro)

Antes de configurar Skills (módulo 03), é necessário: baixar o Claude Desktop (claude.com/download) e fazer upgrade de plano (mínimo Pro) — é pré-requisito para o Claude Code e para o ecossistema de Skills funcionar em capacidade plena.
