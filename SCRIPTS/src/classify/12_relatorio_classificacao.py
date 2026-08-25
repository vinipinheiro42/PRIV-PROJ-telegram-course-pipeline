"""
Le classificacao.txt + canais.txt e gera:
  - canais_classificados.json  (estrutura completa para o pipeline)
  - relatorio_classificacao.txt (distribuicao + fila de revisao)
"""
import sys, json
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from collections import Counter, defaultdict

SCRIPTS_DIR = Path(__file__).resolve().parents[2]

CAT = {
    "00": "Proprio (excluido)",
    "01": "Dados & Analytics",
    "02": "IA / LLM / Agentes",
    "03": "Engenharia de Software",
    "04": "DevOps / Cloud / Infra",
    "05": "CS Fundamentos",
    "06": "Seguranca",
    "08": "Ecommerce / Importacao",
    "09": "Marketing Digital",
    "10": "Vendas & Negociacao",
    "11": "Empreendedorismo / Gestao",
    "12": "Financas & Investimentos",
    "13": "Producao de Midia & Ferramentas",
    "14": "Carreira & Concursos",
    "15": "Idiomas",
    "16": "Desenv. Pessoal & Produtividade",
    "17": "Saude / Fitness / Nutricao",
    "18": "Comportamento / Psicologia",
    "19": "Hobbies & Oficios",
    "20": "Espiritualidade / Esoterico",
    "99": "Descarte / Agregador",
}

# faixa de prioridade -> categorias
FAIXA = [
    (1,  ["16"]),
    (2,  ["01"]),
    (3,  ["02"]),
    (4,  ["08"]),
    (5,  ["05", "03", "04", "06"]),
    (6,  ["09"]),
    (7,  ["13"]),
    (8,  ["11"]),
    (9,  ["10"]),
    (10, ["12"]),
    (11, ["14", "15", "17", "18", "19", "20"]),
]

nomes = {}
for l in open("canais.txt", encoding="utf-8"):
    p = l.strip().split(None, 2)
    if len(p) == 3 and p[0].isdigit():
        nomes[int(p[0])] = {"tipo": p[1], "nome": p[2]}

regs = []
for l in open("classificacao.txt", encoding="utf-8"):
    l = l.strip()
    if not l or l.startswith("#"):
        continue
    cid, pri, sec, sub, conf = l.split("|")
    cid = int(cid)
    regs.append({
        "canal_id": cid,
        "nome": nomes.get(cid, {}).get("nome", "?"),
        "tipo": nomes.get(cid, {}).get("tipo", "?"),
        "categoria_primaria": pri,
        "categorias_secundarias": [] if sec == "-" else sec.split(","),
        "subarea": None if sub == "-" else sub,
        "confianca": {"a": 0.9, "m": 0.6, "b": 0.35}[conf],
        "camada": None,
        "ano_estimado": None,
        "profundidade": {"score": None, "sinais": []},
        "origem": "proprio" if pri == "00" else "corpus",
    })

with open(SCRIPTS_DIR / "data" / "canais_classificados.json", "w", encoding="utf-8") as f:
    json.dump(regs, f, ensure_ascii=False, indent=1)

# ─── relatorio ────────────────────────────────────────────────────────────────
out = []
def p(s=""):
    print(s); out.append(s)

prim = Counter(r["categoria_primaria"] for r in regs)
sec  = Counter(c for r in regs for c in r["categorias_secundarias"])

p("DISTRIBUICAO POR CATEGORIA")
p("=" * 74)
p(f"{'cat':<4} {'nome':<34} {'1a':>5} {'2a':>5} {'total':>6}")
p("-" * 74)
for k in sorted(CAT):
    if prim[k] or sec[k]:
        p(f"{k:<4} {CAT[k]:<34} {prim[k]:>5} {sec[k]:>5} {prim[k]+sec[k]:>6}")
p("-" * 74)
p(f"{'':<4} {'TOTAL (primaria)':<34} {sum(prim.values()):>5}")

p("\n\nVOLUME POR FAIXA DE PRIORIDADE")
p("=" * 74)
acum = 0
for n, cats in FAIXA:
    v = sum(prim[c] for c in cats)
    acum += v
    rot = " + ".join(CAT[c].split(" /")[0].split(" &")[0] for c in cats)
    p(f"  {n:>2}. {rot:<46} {v:>4} canais   (acum {acum})")
p(f"  99. {'Descarte':<46} {prim['99']:>4} canais")
p(f"  00. {'Proprio (fora do corpus)':<46} {prim['00']:>4} canais")

p("\n\nSUBAREAS")
p("=" * 74)
subs = defaultdict(Counter)
for r in regs:
    if r["subarea"]:
        subs[r["categoria_primaria"]][r["subarea"]] += 1
for k in sorted(subs):
    p(f"\n  {k} {CAT[k]}")
    for s, n in subs[k].most_common():
        p(f"       {s:<28} {n:>4}")

baixa = [r for r in regs if r["confianca"] < 0.5]
p(f"\n\nFILA DE REVISAO — confianca baixa ({len(baixa)} canais)")
p("=" * 74)
p("Nome opaco demais para classificar so pelo titulo. A extracao de ementas")
p("resolve automaticamente ao ler as mensagens do canal.")
p("-" * 74)
for r in sorted(baixa, key=lambda x: x["categoria_primaria"]):
    p(f"  {r['categoria_primaria']}  {r['canal_id']:>12}  {r['nome'][:52]}")

with open("relatorio_classificacao.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("\n\nSalvos: canais_classificados.json + relatorio_classificacao.txt")
