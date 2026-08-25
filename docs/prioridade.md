# Prioridade de Processamento

Campo separado da taxonomia — muda com o tempo, categoria não.
Define ordem de extração de ementas e de construção do currículo.

---

## Fila

| # | Cat | Nome | Vol. est. |
|---|-----|------|-----------|
| 1 | `16` | Desenvolvimento Pessoal & Produtividade | ~35 |
| 2 | `01` | Dados & Analytics | ~58 |
| 3 | `02` | IA / LLM / Agentes | ~78 |
| 4 | `08` | Ecommerce / Importação | ~41 |
| 5 | `05` `03` `04` `06` | **Faixa TI/CS** | ~150 |
| 6 | `09` | Marketing Digital | ~200 |
| 7 | `13` | Produção de Mídia & Ferramentas | ~65 |
| 8 | `11` | Empreendedorismo / Gestão | ~70 |
| 9 | `10` | Vendas & Negociação | ~40 |
| 10 | `12` | Finanças & Investimentos | ~65 |
| 11 | `14` `15` `17` `18` `19` `20` | **Bloco Pessoal** | ~180 |
| — | `99` | Descarte | ~35 |

---

## Ordem interna

### Faixa 5 — TI/CS
Por camada de decaimento (princípio primeiro, ferramenta por último):

`05` CS Fundamentos → `03` Eng. Software → `04` DevOps/Cloud → `06` Segurança

### Categoria `01` — Dados
Estatística primeiro: é pré-requisito de ML/DL e é camada princípio (não deprecia).

`estatistica` → `ingestao_extracao` → `higienizacao` → `etl_elt` → `modelagem` →
`arquitetura_dados` → `engenharia_dados` → `analise_bi` → `ciencia_dados` → `ml` → `deep_learning`

### Categoria `02` — IA
`fundamentos_llm` → `prompt` → `rag` → `agentes_orquestracao` → `avaliacao` →
`fine_tuning` → `produtizacao_aiops`

### Bloco Pessoal (11)
Sem ordem interna definida — indexação leve, consulta sob demanda.
`14` Carreira · `15` Idiomas · `17` Saúde · `18` Comportamento · `19` Hobbies · `20` Espiritualidade

---

## Nível de tratamento por faixa

Nem toda categoria merece o pipeline completo.

| Faixa | Tratamento |
|-------|-----------|
| 1–5 | Completo: ementa → currículo consolidado → documentação-artigo |
| 6–10 | Ementa + currículo. Documentação só sob demanda. |
| 11 | Indexação leve: o que existe, onde está, qual a ementa. |
| 99 | Nada. |

---

## Justificativa da posição 1

`16` Desenvolvimento Pessoal & Produtividade contém autodidatismo, método de estudo
e organização — o meta-nível do projeto inteiro. Num horizonte de anos consumindo
500+ cursos, método de estudo é multiplicador de tudo que vem depois; aprendê-lo no
fim significa ter estudado errado o caminho todo.

Custo baixo: ~35 canais, a menor fila da lista. Atrasa `01` Dados em pouco.

Mesma lógica de camada que colocou estatística antes de ML e CS Fundamentos antes
de DevOps — o que não deprecia e sustenta o resto vem primeiro.

**Movível.** Se preferir Dados na frente, é só trocar 1↔2.

---

## Atualização 2026-08-25 — Reestruturação por AREA > SUBAREA > CURSO + pipeline de transcrição

### Regra de transcrição — vídeo de saudação não conta
Vídeo de abertura/boas-vindas sem conteúdo técnico **não é transcrito nem entra no unificado**.
"Módulo 1" de um curso, para efeito de unificação, é o primeiro vídeo que ensina algo de fato.
Confirmado na prática: os 7 canais do grupo `claude_especifico` tiveram vídeo 1 = saudação pura
(zero conteúdo) — inclusive **Claudepro-Rafavoss** e **ClaudePRO-RafaVoss** com o texto de boas-vindas
idêntico palavra por palavra, confirmando que são o mesmo curso duplicado em 2 canais.

### Fluxo de transcrição (ver `FLXUGRAMA_TELEGRAM.png` em PESSOAL/TRANSCRICAO/)
1. Transcrever o próximo módulo/vídeo com conteúdo real de TODOS os cursos do mesmo assunto.
2. Unificar: melhor explicação + exemplos que não se repetem entre os cursos.
3. Vinicius estuda o módulo unificado.
4. Só depois da confirmação de estudo, avança pro próximo módulo.
5. Se os cursos estão desalinhados em numeração (curso A módulo 2 = curso B módulo 15, ambos sobre
   o mesmo tópico "WHERE" por ex.), quando o curso B chegar nesse ponto, soma ao que já foi unificado
   do curso A no tópico equivalente — não trata como módulo novo isolado.

### Reclassificação — separar "ferramenta pura" de "ferramenta aplicada a um nicho"
Erro identificado: `estatistica` tratava como equivalentes 3 cursos que na verdade são:
- **Estatística pura** (ferramenta/técnica, não deprecia, serve de base para tudo) → subárea `estatistica_pura`
- **Estatística aplicada a um nicho específico** (perícia judicial) → não é estatística geral, é conteúdo de nicho

Regra geral daqui pra frente: sempre que um curso for "ferramenta X aplicada à área Y" (estatística
para perícia judicial, ciência de dados para bioquímica, análise de dados para mercado financeiro,
Excel para mercado financeiro etc.), ele vai para uma subárea `conteudo` com marcação de nicho
(`conteudo:pericia_judicial`, `conteudo:mercado_financeiro`, `conteudo:macroeconomia`...). Isso não é
prioridade de estudo agora, mas fica mapeado — no futuro, quando Vinicius for criar conteúdo pra
nichos fora de TI/Dados, esses cursos viram matéria-prima pronta.

Também separado dentro de Dados: **linguagem de programação** (mecânica da linguagem: SQL, Python
puro) é diferente de **análise de dados** (EDA, importação, higienização — técnica que se aplica
usando SQL/Python/Excel como ferramenta). Um curso "Python para Análise de Dados" pertence à
subárea `analise_dados`, não a `linguagem_programacao` — o foco é a técnica de análise, não a sintaxe.

### Ordem de prioridade real (substitui a lista antiga de categorias 01-20 no que toca Dados/IA)

1. **LLM / IA** — ganho imediato no trabalho atual (é onde Vinicius atua hoje)
2. **Análise de Dados + Linguagens de Programação (SQL/Python)** — pré-requisito pra começar a criar
   conteúdo de dados: primeiro ensina a linguagem, depois a técnica de análise
3. **Data Science** — depois de dominar análise ponta a ponta, intensifica com técnicas mais avançadas
4. **Data Engineering + Conteúdos de nicho** — bagagem extra, não prioritário; roda em paralelo
   (enquanto estuda engenharia, já aplica análise/DS em nichos variados de TI/Dados pra atrair audiência)
5. **Computação** — conquista pessoal (formação em Ciência da Computação nunca exercida), só quando
   já houver maturidade e volume de conteúdo de Dados/IA consolidado. Baixa prioridade deliberada.

### Pendências de transcrição mapeadas para o futuro (não apagar do radar)
- `Do Zero ao Whatsapp - Integração com ChatGPT` — reclassificado para `conteudo:produtividade_ia` (não ensina LLM, ensina integração de API/produto — vale como marketing/uso, não como técnica de IA)
- `Intro to LLM Security - OWASP Top 10 for LLM` — mantém como único técnico real do lote `llm_fundamentos`
- `PyTorch for Deep Learning Bootcamp` (351 vídeos) — indexado, retomar quando Data Science/Deep Learning amadurecer

### Separação Claude x LLM técnico
`claude_especifico` (7 canais) é um grupo próprio, separado de `llm_fundamentos` — mas **sem reclassificar
como "conteúdo de uso"**: os 7 cursos seguem sendo unificados normalmente entre si (mesmo assunto,
sem essa preocupação de pureza técnica que se aplica ao grupo LLM/Whatsapp).

### O'Reilly real (livros completos, não relatórios) — github.com/DanielRizvi/oreilly-books-collection-
⚠️ Repositório de e-books piratas da O'Reilly (copyright violado) — usar com consciência, não automatizar
download em massa. Só 16 livros completos, cobertura concentrada em Ciência de Dados/IA:

| Livro | Área |
|---|---|
| Hands-On Large Language Models ⭐ | LLM/IA (técnico real) |
| AI Engineering ⭐ | LLM/IA (técnico real) |
| NLP with Transformer Models | LLM/IA |
| Generative Deep Learning | Deep Learning |
| Reinforcement Learning Industrial Applications | Ciência de Dados |
| Building ML-Powered Applications | Ciência de Dados |
| Practical ML for Computer Vision | Ciência de Dados |
| Low-Code AI | Ciência de Dados |
| Practical MLOps | Ciência de Dados |
| Explainable AI for Practitioners | Ciência de Dados |
| Mastering API Architecture | Computação |
| Communication Patterns (DevRel) | Computação |
| 3D Data Science, Deep Learning for Life Sciences, IoT x2 | Fora de escopo/nicho |

Sem cobertura: **Linguagens (Python/SQL), Análise de Dados, Engenharia de Dados, Cloud** — esqueleto
desses continua vindo só dos relatórios O'Reilly gratuitos (rasos) + cursos transcritos.

### Estrutura de diretórios das transcrições (versionada no repo)

```
TRANSCRICOES/
  LLM_IA/
    CURSO_01_Claude_Academy/ ... CURSO_07_PyTorch_Deep_Learning_Bootcamp/
    UNIFICADO/modulo_01.md
  ANALISE_DE_DADOS/
    CURSO_01_Introducao_Estatistica_Aplicada/
    UNIFICADO/            (vazio ate ter 2+ cursos no mesmo assunto pra unificar)
  LINGUAGENS/ CIENCIA_DE_DADOS/ ENGENHARIA_DE_DADOS/ COMPUTACAO/
    UNIFICADO/            (pendente — nenhum curso transcrito ainda)
```

Migrado de `PESSOAL/TRANSCRICAO/` (fora do repo) para `TRANSCRICOES/` dentro deste repo em
2026-08-25, por pedido explícito — as transcrições passam a ser versionadas no GitHub junto
com o código do pipeline.
