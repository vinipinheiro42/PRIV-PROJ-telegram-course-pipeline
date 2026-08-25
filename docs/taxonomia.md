# Taxonomia — Corpus Telegram (987 canais)

Spec de classificação. Substitui as 14 categorias do `02_categorizar_canais.py`.

Regras gerais:
- **Multi-rótulo.** Um canal pode ter até 3 categorias. `categoria_primaria` + `categorias_secundarias[]`.
- **Nada fica sem categoria.** Se não encaixar, vai para `99` com justificativa.
- **Classificação por LLM**, lendo nome + amostra de mensagens. Keyword-match falha em ~35% do corpus.

---

## BLOCO A — TÉCNICO

### 01. Dados & Analytics
Subáreas (ordem de currículo, não de prioridade):
`estatistica` · `ingestao_extracao` · `higienizacao` · `etl_elt` · `modelagem` ·
`arquitetura_dados` · `engenharia_dados` · `analise_bi` · `ciencia_dados` · `ml` · `deep_learning`

Inclui: SQL, Python para dados, Pandas, Spark, Airflow, dbt, BigQuery, Databricks,
Power BI, Excel analítico, estatística aplicada.
Sinais: "data science", "engenharia de dados", "analytics", "machine learning", "SQL", nomes Asimov/DSA/Preditiva.

### 02. IA / LLM / Agentes
Subáreas: `fundamentos_llm` · `prompt` · `rag` · `agentes_orquestracao` · `fine_tuning` ·
`avaliacao` · `produtizacao_aiops` · `ia_generativa_visual`*

*IA generativa de imagem/vídeo recebe também rótulo secundário `13`.

Inclui: LangChain, n8n aplicado a agentes, OpenAI, Claude, RAG, MCP, engenharia de prompt.
Cuidado: canal de automação no-code sem componente LLM vai para `13`, não aqui.

### 03. Engenharia de Software
Backend, frontend, mobile, linguagens (Go, C#, Java, Python dev, Rust, Kotlin),
Clean Code, arquitetura de software, testes/QA, Git/GitHub, APIs.
Órfãos identificados: Dominando Git e GitHub · Go · MBA FullCycle · Pluralsight ·
Zero To Mastery · Dometrain · Pack Milan Jovanovic · DC Academy · Hashtag/DevWorldHub

### 04. DevOps / Cloud / Infra
Docker, Kubernetes, Linux, AWS, Azure, Terraform, shell, redes, serverless, VPS.

### 05. CS Fundamentos
Algoritmos, estruturas de dados, sistemas operacionais, compiladores, assembly,
matemática/lógica computacional, teoria.
**Hoje só 3 canais — artefato de classificação.** Material real está disperso em `03`
(LeetCode, C/C++, ARM Assembly, Master the Coding Interview, Fundamentos de Arquitetura).
Camada 1: não deprecia.

### 06. Segurança
Pentest, cibersegurança, OWASP, LLM security, forense.

### 07. ~~TI / Suporte / Hardware~~ — DISSOLVIDA
Categoria descartada. O único canal de manutenção de celular foi apagado do Telegram
pelo usuário. Manutenção de PC/hardware é interesse pessoal → vai para `19`.

ID `07` fica vago (não reutilizar — IDs estáveis).

**Reclassificação dos candidatos originais:**
- `Método MW Montagem e Manutenção de Computadores` → `19` Hobbies & Ofícios
- `Gênio do Celular` · `Dominando o Celular` · `PhoneMaker` → `13` Produção de Mídia
  (são sobre *usar* o celular para conteúdo/filmagem, não sobre reparo — erro da
  triagem inicial)

---

## BLOCO B — NEGÓCIO

### 08. Ecommerce / Importação
Subáreas: `marketplace` (ML, Shopee, Shein, Amazon) · `dropshipping` · `importacao` ·
`loja_propria` · `logistica_fiscal`
Órfãos: Meu E-commerce no Ar · Universidade DropTool · Achadinhos VIP ·
Mentoria Varejo do Futuro · Acelerando Faturamento de Loja · Clothing Brand Blueprint ·
Lucrando com a Ton · E-com 360º

### 09. Marketing Digital
**Maior categoria do corpus (~200 canais estimados).**
Subáreas: `trafego_pago` · `organico_social` · `copywriting` · `funis_lancamento` ·
`seo_gmn` · `dark_faceless` · `gringa_dolar` · `afiliados` · `branding`

Padrões dos órfãos:
- **dark/faceless**: Darkgram, AutoDark, DarkTube, Canal Dark, Insta Dark, Perfis Anônimos
- **gringa/dólar**: SMART DOLLAR, Meta Dolar, Mecanismo Dólar, Viver de Dólar, Sem Fronteiras
- **funis/ads**: Easy Funnels, Russell Brunson, ADS 100X, Subido PRO, GTM Pro, Profissão Tracker
- **tiktok shop**: DOTTS, TikTok Shop Million, Stefan Georgi
- **conteúdo/cortes**: Fabrica de Cortes, Expert em Cortes, Thumbnails Que Vendem, Matt Par

### 10. Vendas & Negociação
Distinto de `09`: técnica de venda, prospecção, negociação, persuasão, SDR/closer.
Órfãos: Jordan Belfort Straight Line · Grant Cardone (3) · Kenrick Cleveland ·
Chase Hughes · Negociação Avançada · Demanda Infinita · Método Pulse · Vendedor Automático

### 11. Empreendedorismo / Gestão / Agência
Gestão de empresa, operação de agência, SaaS, produtização de serviço, marca pessoal,
liderança, processos, high ticket, mentoria como negócio.
Órfãos: G4 Educação · Conquer Business School · Acelerador Empresarial ·
Meu Sucesso (Flavio Augusto) · Outbox Club · SMMA Agency Secrets · Micro SaaS Milionário ·
Savvy SAAS · Serviços Produtizados · Protocolo High Ticket · Viver de Mentoria ·
Brand School · Viver de Marca · Marca Pessoal

### 12. Finanças & Investimentos
Subáreas: `investimentos` · `milhas` · `imoveis_leiloes` · `cripto` · `financas_pessoais` ·
`financas_empresariais` · `matematica_financeira`
Órfãos: Anunciando Imóveis · Rocket Imob Ads · Viver de Aluguel · Licitante Extremo ·
Manual do Milhão · Imã do Dinheiro · Segredos da Independência

---

## BLOCO C — FERRAMENTAS & MÍDIA

### 13. Produção de Mídia & Ferramentas
Edição de vídeo (CapCut, Premiere), design (Canva, Figma), fotografia, motion,
OBS/live, no-code e web builders (Framer, Lovable, Notion como ferramenta),
automação no-code sem LLM (Make, Integromat, Zapier).
Órfãos: Celular VFX · Gravação Mobile · Um Estúdio no Bolso · OBS Studio ·
FigLayer · Framer Career Accelerator · Start Web · LovablePRO · ADAPTA

Nota: sobreposição frequente com `02` e `09` — usar multi-rótulo.

---

## BLOCO D — PESSOAL

### 14. Carreira & Concursos
LinkedIn, currículo, entrevista, transição de carreira, concurso público,
certificação profissional, nômade digital/imigração.
Órfãos: CGE-SP Auditor TI · CNU · Engenharia de Produção Transpetro ·
Keep Nomade · Manual do Nomade · Projeto Maple · Soft Skills StartSe

### 15. Idiomas
Inglês, espanhol, italiano, mandarim, método poliglota.

### 16. Desenvolvimento Pessoal & Produtividade
**Grande bloco escondido nos órfãos (~35).**
Autodidatismo, método de estudo, produtividade, organização, oratória/comunicação,
alta performance, mentalidade.
Órfãos: LifeOS (Ali Abdaal) · Método Vida Organizada · Pro_Organizer ·
Aprenda a Aprender (2) · Estudonauta · Código Reverso · Ultra Inteligência (2) ·
Pensamento Crítico (2) · A Ciência do Sucesso · M.A.P Alta Performance (2) ·
Execução Máxima · Comunicadores Magnéticos (2) · Voz de Respeito · Destruidor de Timidez ·
Notion Money Academy · Café com Notion (2) · Jeff Su Workspace · Casa do Saber · MindValley

### 17. Saúde / Fitness / Nutrição
Treino, calistenia, nutrição, hipertrofia, saúde mental clínica.
Órfãos: Universidade Maromba · Técnica com Brutalidade (2) · Mentes Ansiosas ·
Mentes Depressivas · Educate Detox · Quiropraxia Japonesa

### 18. Comportamento / Psicologia / Neurociência
Neurociência, psicanálise, filosofia, sociologia, inteligência emocional,
linguagem corporal, relacionamento.
Órfãos: Não Minta pra Mim (Ricardo Ventura) · Você Será Um Homem Meu Filho · Moporã

### 19. Hobbies & Ofícios
Tag livre, sem subcategoria. Gastronomia, cerveja, churrasco, astronomia, xadrez,
adestramento, cutelaria, costura, obra/reforma, marcenaria, música,
manutenção de PC e hardware.
Órfãos: Tudo Sobre Bolos · Corte e Costura · Fórmula de Limpeza · Projeto Autossuficiência ·
Orçamento de Obras · TPM Manutenção Produtiva · Purple Sunset · Método KW Bebidas

### 20. Espiritualidade / Esotérico
**Categoria nova — não existia no índice antigo (~12 canais).**
Ocultismo, esoterismo, filosofia espiritual, comunidades fechadas.
Órfãos: Apollyon (2) · Sathariel · Aeternum · New Rome · Root Acess · Introspectus ·
Defesa do Dharma · Viva O Infinito · A Ordem dos Estrategistas · Tio Huli · Contra a Onda (2)

---

## BLOCO E — DESCARTE

### 99. Agregador / Ruído / Vazio
Não é curso: repositório de links, comunidade de pirataria, canal de teste, vazio.
~35 órfãos: Acervo Curs**s · Acervo do Conhecimento · Best Telegram Channels ·
Black Wolf · CURS**S GRÁTIS · Courses Online Hub · Terabox (2) · GDRIVE FREE ·
Hub da Sdw · Popular Cursos (3) · Puxadas SDW · Sdw Community (2) · Tiger Eye ·
Lista de Cursos Inside · Teste · felipe · Membros da Turma · Black Gaming · Deschamps (2)

Heurística já implementada no `e_agregador()` do script 02 — manter e expandir.

---

## Exclusões confirmadas

`Bit42 - Empreendendo com Dados` (id 2855685984) — grupo do próprio usuário.
**Excluído do corpus.** Não classificar, não extrair.

---

## Campos de saída do classificador

```json
{
  "canal_id": 0,
  "nome": "",
  "tipo": "canal|grupo",
  "categoria_primaria": "01",
  "categorias_secundarias": [],
  "subarea": "",
  "camada": "principio|arquitetura|ferramenta|interface",
  "ano_estimado": null,
  "profundidade": {"score": 0.0, "sinais": []},
  "confianca": 0.0,
  "origem": "corpus|proprio|comprado"
}
```

`prioridade` fica em arquivo separado — muda com o tempo, categoria não.
