"""
Passo 2: lê canais.txt e categoriza cada canal por área
usando correspondência de palavras-chave no nome.
Gera canais_categorizados.txt e um resumo por categoria.
"""

from collections import defaultdict

CATEGORIAS = {
    "01 - Dados / Data Science / Analytics / SQL": [
        "data science", "machine learning", "deep learning", "preditiva",
        "analytics", "analise de dados", "análise de dados", "data analyst",
        "data engineer", "engenharia de dados", "mlops", "llm", "ai and",
        "artificial intelligence", "inteligencia artificial", "inteligência artificial",
        "asimov", "pycaret", "pytorch", "tensorflow", "scikit", "pandas",
        "numpy", "bi analyst", "business intelligence", "power bi",
        "tableau", "metabase", "bigquery", "spark", "pyspark", "airflow",
        "dbt", "databricks", "snowflake", "ciencia de dados", "ciência de dados",
        "data world", "data driven", "formação em ciência", "cientista de dados",
        "master of data", "formacao data", "formação data", "estatistica",
        "estatística", "probabilidade", "cientista do marketing",
        "analista de dados", "analista financeiro", "fp&a", "excel para",
        "excel pro", "excel basico", "excel avancado", "vba", "power query",
        "macroeconomia", "pesquisa macro",
        # Banco de Dados / SQL
        "sql", "postgresql", "mysql", "mongodb", "redis",
        "banco de dados", "database", "nosql", "oracle",
        "sqlite", "cassandra", "elasticsearch",
    ],
    "02 - IA / LLMs / Agentes / Automação": [
        "agentes de ia", "agente de ia", "ai agents", "ia agent",
        "langchain", "openai", "hugging face", "llm", "gpt", "claude",
        "gemini", "prompt engineering", "engenharia de prompts", "n8n",
        "automação com ia", "automacao com ia", "ia revolution",
        "ia academy", "ia makers", "ia na prática", "ia para",
        "escola da ia", "mestre da ia", "mestre do claude",
        "claude academy", "ia legacy", "ia lab", "ia boost",
        "ruptura viral ia", "programa ia", "desenvolvimento de ia",
        "rag", "generative ai", "gen ai", "llm security",
        "the ai", "ai creator", "ai clone", "ai image", "ai video",
        "ai automation", "automation agency", "ai engineer",
        "make.com", "zapier", "integromat", "automação sem limites",
        "automacao sem limites", "escola da automação", "escola de automação",
        "gestor de automação", "gestor de automacao",
        "automacoes", "automações", "automatik", "nocode ia",
        "stable diffusion", "midjourney", "sora ai", "ai saas",
        "end-to-end ai", "ai engineering", "ai revolution",
        "inteligência artificial impressionador", "criadores de conteudo com ia",
        "comunidade lendár.i.a", "comunidade lendaria ia",
        "pense academy", "agência organizada",
    ],
    "03 - Programação / Desenvolvimento": [
        "python", "java ", "golang", "go para", "go -", "rust",
        "c# ", "c#-", "c sharp", "kotlin", "swift", "flutter",
        "react", "node", "javascript", "typescript", "php", "ruby",
        "scala", "elixir", "lua ", "assembly",
        "backend", "frontend", "fullstack", "full stack", "full cycle",
        "api ", "rest api", "graphql", "grpc", "microsserviço", "microservico",
        "programação", "programacao", "lógica de programação",
        "logica de programacao", "orientação a objetos",
        "design patterns", "clean code", "clean arch",
        "arquitetura de software", "arquiteto de software",
        "software design", "software engineer", "engenharia de software",
        "algoritmos", "estrutura de dados", "leetcode", "coding",
        "desenvolvimento web", "web dev", "vibe coding",
        "salesforce", "sap", "git ", "github", "dominando git",
        "lógica de prog", "logica de prog", "cod3r",
        "desenvolvimento de software", "concorrente", "assíncrona",
        "mobile development", "flutter", "dart", "expo",
        "testes", "quality assurance", "qa ", " qa,",
        "programmer", "developer", "cubos academy",
        "algorithm alphas", "dometrain", "low level",
        "arm assembly", "introdução a programação",
        "formação em lógica", "formação lógica",
    ],
    "04 - DevOps / Cloud / Infra": [
        "devops", "docker", "kubernetes", "k8s", "linux", "aws",
        "azure", "gcp", "google cloud", "terraform", "ansible",
        "jenkins", "ci/cd", "observabilidade", "monitoramento",
        "sre", "rancher", "helm", "cloud computing", "infra",
        "servidor vps", "administrador de rede", "shell script",
        "bash ", "powershell", "networking", "redes de comp",
        "trilha cloud", "formação devops", "devops pro",
        "devops bootcamp", "devops ninja", "formação docker",
        "formação aws", "aws impressionador",
    ],
    "05 - Segurança / Hacking / Pentest": [
        "hacking", "hack", "pentest", "cibersegurança", "cybersecurity",
        "segurança", "owasp", "invasão", "invasao", "ctf",
        "ethical hack", "cks ", "ckad", " cka",
        "espionagem digital", "deep web",
    ],
    "06 - Computação / CS Fundamentos": [
        "computer science", "computação", "computacao",
        "sistemas operacionais", "sistema operacional",
        "compiladores", "hardware", "arquitetura de computadores",
        "theory of computation", "baixo nível", "baixo nivel",
        "estruturas de dados e algoritmos",
        "matemática financeira", "matemática discreta",
        "engenharia de produção",
    ],
    "07 - Idiomas": [
        "inglês", "ingles", "english", "espanhol", "italiano",
        "mandarim", "chinês", "chines", "japonês", "frances",
        "francês", "alemão", "poliglota", "fluency", "idioma",
        "language", "toefl", "ielts", "fluent",
    ],
    "08 - Negócios / Marketing Digital / Vendas": [
        "marketing digital", "tráfego", "trafego", "anuncio", "anúncio",
        "google ads", "facebook ads", "meta ads", "tiktok ads",
        "copywriting", "copy ", "funil", "lançamento", "lancamento",
        "afiliado", "infoproduto", "hotmart", "kiwify",
        "monetiza", "vendas", "venda ", "prospecção",
        "negócios", "negocios", "empreendedorismo", "startup",
        "agência", "agencia", "smm ", "seo ", "tráfego pago",
        "social media", "conteudo para", "conteúdo para",
        "maquina de vendas", "máquina de vendas",
        "escala", "faturamento", "conversão", "prospectar",
        "método", "mentoria", "mentoring", "high ticket",
        "low ticket", "outbox", "creator economy",
        "influencer", "marca pessoal", "personal brand",
        "whatsapp", "instagram dark", "darkgram",
    ],
    "09 - E-commerce / Dropshipping": [
        "e-commerce", "ecommerce", "dropship", "dropshipping",
        "mercado livre", "shopee", "amazon", "shein", "importação",
        "importacao", "loja virtual", "estoque", "print on demand",
        "tiktok shop", "dropshipper", "mapa do drop",
    ],
    "10 - Finanças / Investimentos": [
        "finanças", "financas", "investimento", "milhas aéreas",
        "milhas rentáveis", "milhas ", "cripto", "bitcoin",
        "renda fixa", "renda variável", "tesouro",
        "fundo imobiliário", "fii", "bolsa de valores",
        "ações", "acoes", "financeiro", "cfp", "cpa",
        "economia", "contabilidade", "imóvel", "imovel",
        "leilão", "leilao", "registro de imóvel", "registro de imovel",
        "renda passiva", "independência financeira",
    ],
    "11 - Produtividade / Carreira / Soft Skills": [
        "produtividade", "liderança", "lideranca", "gestão",
        "aprenda a aprender", "autodidatismo", "soft skills",
        "carreira", "linkedin", "emprego", "concurso",
        "notion", "obsidian", "pkm", "life os",
        "execução", "metodologia", "alta performance",
        "tdah", "foco", "hábito",
    ],
    "12 - Outros / Comportamento / Saúde": [
        "neurociência", "neurociencia", "psicologia", "psicanálise",
        "psicanalise", "mindset", "coaching", "meditação", "meditacao",
        "saúde", "saude", "nutrição", "nutricao", "treino",
        "calistenia", "academia", "esporte", "adestramento",
        "filosofia", "estoicismo", "autoajuda", "despertar",
        "religiao", "religião",
    ],
    "13 - Fotografia / Vídeo / Design / Conteúdo": [
        "fotografia", "foto mobile", "edição de vídeo", "edicao de video",
        "capcut", "canva", "figma", "design ", "motion",
        "filmagem", "reels", "shorts", "youtube", "thumbnail",
        "video creator", "conteúdo", "conteudo", "criador",
        "celular vfx", "gravação mobile", "obs studio",
        "videos animados", "cortes", "fabrica de cortes",
    ],
    "14 - Gastronomia / Artesanato / Outros Off-Topic": [
        "hamburgueria", "hambúrguer", "cerveja artesanal", "churrasco",
        "barista", "cafés", "cozinha", "gastronomia", "bolos",
        "pedreiro", "construção", "cutelaria", "costura",
        "corte e costura", "moda infantil", "artesanal",
    ],
}

def categorizar(nome: str) -> str:
    nome_lower = nome.lower()
    for categoria, palavras in CATEGORIAS.items():
        for palavra in palavras:
            if palavra in nome_lower:
                return categoria
    return "Sem Categoria"

# Lê canais.txt
canais = []
with open("canais.txt", encoding="utf-8") as f:
    linhas = f.readlines()[2:-2]  # pula cabeçalho e rodapé

for linha in linhas:
    partes = linha.strip().split(None, 2)
    if len(partes) == 3:
        cid, tipo, nome = partes
        canais.append({"id": cid, "tipo": tipo, "nome": nome})

# Categoriza
por_categoria = defaultdict(list)
for canal in canais:
    cat = categorizar(canal["nome"])
    canal["categoria"] = cat
    por_categoria[cat].append(canal)

# Exibe resumo
print(f"Total de canais: {len(canais)}\n")
print(f"{'Categoria':<45} {'Qtd':>5}")
print("-" * 52)
for cat in sorted(por_categoria, key=lambda c: -len(por_categoria[c])):
    print(f"{cat:<45} {len(por_categoria[cat]):>5}")

# Salva arquivo detalhado
with open("canais_categorizados.txt", "w", encoding="utf-8") as f:
    for cat in sorted(por_categoria):
        f.write(f"\n{'='*70}\n")
        f.write(f"  {cat}  ({len(por_categoria[cat])} canais)\n")
        f.write(f"{'='*70}\n")
        for c in sorted(por_categoria[cat], key=lambda x: x["nome"]):
            f.write(f"  {c['id']:<15} {c['tipo']:<7} {c['nome']}\n")

print("\nDetalhes salvos em canais_categorizados.txt")
