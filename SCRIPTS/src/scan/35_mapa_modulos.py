"""
Gera o MAPA MODULO -> VIDEO de uma subarea, a partir das ementas + regras de atribuicao.

Ponte entre a etapa 4.5 (grade) e a 1.4 (transcricao): a GRADE diz quais subtopicos existem
em cada modulo, mas quem transcreve precisa de (canal_id, msg_id). Este script resolve isso
lendo as ementas ja geradas por `34_ementa_subarea.py` e aplicando REGRAS EXPLICITAS de
capitulo+titulo -> modulo.

Por que ler da ementa em vez de digitar os msg_id na mao: msg_id errado transcreve o video
errado silenciosamente. A ementa e a fonte de verdade.

Um mesmo video pode servir VARIOS modulos (comum no Joao Paulo, onde 1 video = 1 capitulo
inteiro com 3-22 sub-aulas). O mapa registra `modulos: [1, 2, 4]` nesse caso, e a transcricao
roda UMA vez por video.

Uso:
    python 35_mapa_modulos.py excel --modulos 1,2,3
    python 35_mapa_modulos.py excel --modulos 1,2,3 --dry-run

Saida:
    TRANSCRICOES/LINGUAGENS/UNIFICADO/MAPA_MODULOS_<subarea>.yaml
"""

import re
import sys
import argparse
import unicodedata
from pathlib import Path
from collections import OrderedDict

import yaml

RAIZ_SCRIPTS = Path(__file__).resolve().parents[2]
RAIZ_REPO = RAIZ_SCRIPTS.parent
TRANSCRICOES = RAIZ_REPO / "TRANSCRICOES"


def norm(s: str) -> str:
    """minuscula sem acento, para casar titulo de forma robusta"""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s).strip().lower()


# ==========================================================================================
# REGRAS DE ATRIBUICAO — Excel
# Fonte da verdade pedagogica: TRANSCRICOES/LINGUAGENS/UNIFICADO/GRADE_excel.md
#
# Formato: (curso, capitulo, [palavras-chave do titulo] ou None) -> [modulos]
#   - palavras-chave None  = todo o capitulo vai para esses modulos
#   - palavras-chave lista = so os videos cujo titulo contem QUALQUER uma delas
#   - a primeira regra que casar vence (ordem importa: excecoes ANTES da regra geral)
# ==========================================================================================
REGRAS_EXCEL = [
    # ---------------- IMPRESSIONADOR (canal 2013082098) ----------------
    # cap 03 Conceitos Introdutorios -> tudo em M1
    ("I", 3, None, [1]),

    # cap 04 Atalhos -> tudo em M3
    ("I", 4, None, [3]),

    # cap 05 Formatacao: EXCECOES primeiro (conteudo que a grade move para outros modulos)
    ("I", 5, ["ajustar linhas", "ocultar linhas", "agrupar linhas", "excluir e limpar"], [1]),
    ("I", 5, ["colagem especial"], [5]),
    ("I", 5, ["congelar paineis"], [19]),
    ("I", 5, ["tabelas -"], [7]),
    # regra geral do cap 05 -> M2 (formatacao + formatacao condicional)
    ("I", 5, None, [2]),

    # cap 06 Funcoes Basicas -> M4, exceto Trancamento Total e Auditoria de Formulas -> M5
    ("I", 6, ["trancamento total"], [5]),
    ("I", 6, ["auditoria de formulas"], [5]),
    ("I", 6, None, [4]),

    # cap 07 Classificar e Filtrar -> M6 inteiro
    ("I", 7, None, [6]),

    # cap 08 Ferramentas de Dados: so o video de Intervalos Nomeados serve o M5 por enquanto
    # (o resto do capitulo e Texto p/ Colunas / Validacao / Remover Duplicadas -> M8, futuro)
    ("I", 8, ["intervalos nomeados"], [5]),

    # cap 19 Truques e Ferramentas: so Formulas 3D serve o M5 por enquanto
    ("I", 19, ["formulas 3d"], [5]),

    # ---------------- CURSO COMPLETO (canal 1914583658) ----------------
    # cap 01 Introducao -> M1 (menos "Quem serao seus instrutores", que nao e conteudo)
    ("C", 1, ["quem serao seus instrutores"], []),          # descarta
    ("C", 1, None, [1]),

    # cap 02 Primeiros passos: EXCECOES primeiro
    ("C", 2, ["teclas de atalho"], [3]),
    ("C", 2, ["formatacao basica"], [2]),
    ("C", 2, ["operacoes aritmeticas"], [4]),
    ("C", 2, ["trancamento"], [5]),
    ("C", 2, ["copiar e colar"], [5]),
    ("C", 2, ["exercicio proposto - formatacao"], [2]),
    # regra geral do cap 02 -> M1
    ("C", 2, None, [1]),

    # cap 04 Mais topicos de edicao e formatacao: EXCECOES primeiro
    ("C", 4, ["autopreenchimento"], [4]),
    ("C", 4, ["validacao"], [8]),
    ("C", 4, ["congelamento"], [19]),
    ("C", 4, ["protecao"], [19]),
    ("C", 4, ["impressao"], [19]),
    # regra geral do cap 04 -> M2 (imagens, formas, hiperlink, form. condicional, comentarios)
    ("C", 4, None, [2]),

    # cap 05 Primeiras formulas -> M4 (texto, data/hora, logicas, matematicas/estatisticas)
    ("C", 5, None, [4]),

    # cap 06 Tabelas e filtros -> M6 (classificacao e filtros)
    ("C", 6, None, [6]),

    # ---------------- JOAO PAULO (canal 1399686813) ----------------
    # 1 video = 1 capitulo inteiro. Um video serve varios modulos de uma vez.
    ("J", 1, None, []),                    # cap 1 Introducao: so recado/como fazer o curso
    ("J", 2, None, [1, 2, 4]),             # Basicao: ambiente + formatacao + primeiras formulas
    ("J", 3, None, [2, 4, 5, 9, 12]),      # Fundamentos: referencia, colar especial, texto, logica
    ("J", 4, None, [2, 9]),                # Ferramentas Importantes: form. condicional + SE
    ("J", 6, None, [3, 5, 6]),             # Para Acelerar: atalhos, nomes, localizar/substituir
]

CURSOS_EXCEL = {
    "I": {
        "canal_id": 2013082098,
        "nome": "Excel Impressionador - Hashtag",
        "ementa": "2013082098_Excel_Impressionador_Hashtag_Treinamentos_reindexado_por_.md",
        "pasta": "CURSO_EXCEL_01_Impressionador_Hashtag",
        "padrao_cap": r"^(\d{1,2})\.\s+(.+?)(?:\s+-\s+Indexado.*)?$",
    },
    "C": {
        "canal_id": 1914583658,
        "nome": "Curso Completo de Excel",
        "ementa": "1914583658_Curso_Completo_de_Excel.md",
        "pasta": "CURSO_EXCEL_02_Curso_Completo",
        "padrao_cap": r"^(\d{1,2})\s*-\s*(.+)$",
    },
    "J": {
        "canal_id": 1399686813,
        "nome": "O Curso Completo Microsoft Excel - Joao Paulo de Lira",
        "ementa": "1399686813_O_Curso_Completo_Microsoft_Excel_Joao_Paulo_de_Lira.md",
        "pasta": "CURSO_EXCEL_03_Joao_Paulo_Lira",
        "padrao_cap": r"^(\d{1,2})\.\s+(.+)$",
    },
}


def parse_ementa(caminho: Path, padrao_cap: str):
    """Extrai [(msg_id, capitulo_num, titulo_subtopico)] de um arquivo de ementa."""
    itens = []
    for ln in caminho.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*\d+\.\s+\[.*?\]\s+(.*)", ln)
        if not m:
            continue
        bruto = m.group(1)
        msgm = re.search(r"msg\s+(\d+)\)_\s*$", bruto)
        if not msgm:
            continue
        msg_id = int(msgm.group(1))
        corpo = re.sub(r"\s*_\([^)]*\)_\s*$", "", bruto)
        segs = [s.strip() for s in corpo.split("|") if s.strip()]

        cap_num = None
        cap_nome = None
        for s in segs:
            cm = re.match(padrao_cap, s)
            if cm:
                cap_num = int(cm.group(1))
                cap_nome = cm.group(2).strip()
                break

        # subtopico: preferir o segmento "=N. Nome" (Impressionador); senao o primeiro segmento
        sub = None
        for s in segs:
            sm = re.match(r"^=\d{1,3}\.\s+(.*?)(?:\s+-\s+Indexado.*)?$", s)
            if sm:
                sub = sm.group(1).strip()
                break
        if sub is None:
            sub = re.sub(r"^#\w+\d*\s*", "", segs[0]).strip()
            sub = re.sub(r"^\d{1,3}\s+", "", sub)
        # Joao Paulo: o 1o segmento e so "#BlockNNN" e sobra vazio. Nesse caso o titulo util
        # e o proprio nome do capitulo (1 video = 1 capitulo inteiro nesse curso).
        if not sub and cap_nome:
            sub = cap_nome

        itens.append((msg_id, cap_num, sub))
    return itens


# ==========================================================================================
# REGRAS DE ATRIBUICAO — SQL
# Fonte da verdade pedagogica: TRANSCRICOES/LINGUAGENS/UNIFICADO/GRADE_sql.md
# Espinha dorsal = track [MySQL] do Impressionador (caps. 32-45). SQL Server/PostgreSQL/Oracle
# do mesmo curso ficam de fora por enquanto (viram modulo 15, apendice de sintaxe, mais tarde).
# ==========================================================================================
REGRAS_SQL = [
    # ---------------- IMPRESSIONADOR — track [MySQL] (canal 2144844308) ----------------
    ("I", 32, None, [1]),   # Introducao
    ("I", 33, None, [1]),   # Instalacao e Importacao do BD
    ("I", 34, None, [1]),   # Consultas Basicas (SELECT, AS, LIMIT/OFFSET, DISTINCT, ORDER BY)
    ("I", 35, None, [2]),   # Filtros (WHERE, AND/OR/NOT, IS NULL, LIKE, IN, BETWEEN)
    ("I", 36, None, [3]),   # Operacoes Basicas e Funcoes de Agregacao
    ("I", 37, None, [3]),   # Agrupamentos (GROUP BY, WHERE, HAVING)
    ("I", 43, None, [2]),   # CRUD (tipos de dados, CREATE/SHOW/DROP TABLE, constraints, DML)

    # ---------------- IFPB (canal 1871064487) ----------------
    ("IFPB", 1, None, [1]),  # Conceitos Basicos (dado, SGBD, DBA etc)
    # cap 8 "A linguagem SQL" mistura Introducao/Manipulando Dados/Consultas — via titulo
    ("IFPB", 8, ["introducao", "tipos de dados sql", "baixando e utilizando"], [1]),
    ("IFPB", 8, ["manipulando dados", "insercao", "atualizacao", "exclusao"], [2]),
    ("IFPB", 8, ["consultas basicas", "valores nulos", "ordenando o resultado"], [2]),
    ("IFPB", 8, ["funcoes agregadas", "agrupamento"], [3]),

    # ---------------- MASTER MODERN SQL (canal 3612618267) ----------------
    ("M", 2, ["introduction to rdbms", "master sql commands"], [1]),
    ("M", 2, ["postgresql installation"], [1]),
    ("M", 2, ["create our first table", "insert records", "sql update query",
              "sql delete query", "drop vs truncate", "sql alter keyword"], [2]),
    ("M", 3, ["what is group by"], [3]),

    # ---------------- BOOTCAMP SQL + POWER BI (canal 3601747280) ----------------
    ("B", 1, None, [1]),  # Getting Started with SQL MySQL
    ("B", 2, ["installing mysql", "creating your first database"], [1]),
    ("B", 2, ["crud operations"], [2]),
    ("B", 3, None, [2]),  # Module 3 Constraints in SQL
    ("B", 4, ["filtering with where"], [2]),
    ("B", 4, ["sorting with order by", "using limit"], [1]),
    ("B", 4, ["aggregate functions", "group by clause", "having clause",
              "common mistakes"], [3]),

    # ---------------- PYTHON AND SQL ESSENTIALS (canal 3281734446) ----------------
    # so o capitulo 1 e SQL - o resto do curso (cap 2+) e Python puro, fora do escopo sql.
    ("E", 1, ["sql introduction", "client & server setup", "database objects theory",
              "hands-on  database objects"], [1]),
    ("E", 1, ["hands-on  crud operations", "sql dml - update delete truncate"], [2]),
    ("E", 1, ["having clause"], [3]),

    # ==================== MODULOS 4-6 (2026-09-09) ====================
    # Fonte: GRADE_sql.md, secao "Esqueleto dos modulos seguintes".

    # ---------------- IMPRESSIONADOR - track [MySQL] (canal 2144844308) ----------------
    ("I", 38, None, [4]),  # Variaveis no MySQL (Introducao, User-Defined Variables, CAST)
    ("I", 39, None, [4]),  # Funcoes de Texto e Data no MySQL
    ("I", 40, None, [5]),  # Joins (PK/FK, tabela fato/dimensao, INNER/LEFT/RIGHT/CROSS, UNION)
    ("I", 41, None, [6]),  # Funcoes Condicionais (IF, IFNULL/ISNULL/NULLIF, CASE-THEN)

    # ---------------- IFPB (canal 1871064487) ----------------
    # cap 7 "Algebra Relacional" mistura operacoes basicas/de conjunto com juncao - so a parte
    # de juncao entra no modulo 5.
    ("IFPB", 7, ["juncao", "equijuncao", "divisao"], [5]),
    # cap 8 "A linguagem SQL" (Consultas): os itens de juncao dentro desse capitulo guarda-chuva.
    ("IFPB", 8, ["equijuncao", "juncao natural", "juncao externa"], [5]),

    # ---------------- MASTER MODERN SQL (canal 3612618267) ----------------
    ("M", 3, ["sql joins explained"], [5]),

    # ---------------- BOOTCAMP SQL + POWER BI (canal 3601747280) ----------------
    ("B", 5, None, [5]),  # Relationships Joins (practical queries + types of joins)

    # ---------------- PYTHON AND SQL ESSENTIALS (canal 3281734446) ----------------
    ("E", 1, ["various date functions"], [4]),
    ("E", 1, ["sql joins"], [5]),
    ("E", 1, ["case & coalesce"], [6]),

    # ==================== MODULOS 7-13 (2026-10-06) ====================
    # Fonte: ementa real de cada curso (nao o esqueleto de GRADE_sql.md, que e DRAFT e
    # tinha erro - ex: IFPB nao tem subqueries/transactions do jeito que o esqueleto supunha,
    # confirmado so apos ler a ementa de verdade). Curso "B" (Bootcamp SQL+PowerBI) excluido
    # de proposito - removido como fonte em 2026-09-24 (feedback_excluir_cursos_bi).

    # ---- MODULO 7: Views e Views Materializadas ----
    ("I", 42, None, [7]),                                    # [MySQL] Views
    ("IFPB", 8, ["visoes"], [7]),                             # 18. Visoes (msg 105)
    ("M", 3, ["mastering views", "materialized views"], [7]),
    ("E", 1, ["union, intersect functions & views", "materialized view"], [7]),

    # ---- MODULO 8: Subqueries (escalar, lista, EXISTS/NOT EXISTS, CTEs) ----
    ("I", 45, None, [8]),                                     # [MySQL] Subqueries
    ("IFPB", 8, ["consultas aninhadas"], [8]),                 # cobre as 2 (normal + correlacionada)
    ("M", 3, ["understanding subqueries"], [8]),
    ("E", 1, ["common table expressions"], [8]),

    # ---- MODULO 9: Window Functions ----
    # I (MySQL track) e IFPB NAO cobrem - confirmado, nao fabricar.
    ("M", 3, ["mastering window functions"], [9]),
    ("E", 1, ["analytics using window functions"], [9]),

    # ---- MODULO 10: Functions e Stored Procedures ----
    ("I", 44, None, [10]),                                     # [MySQL] Functions e Stored Procedures
    # cap 9 "Integridade de Bancos de Dados" tem 3 subsecoes (Assertivas/Gatilhos/Procedimentos
    # Armazenados) mas o titulo individual de cada video NAO carrega o nome da subsecao (so
    # Impressionador preserva isso) - por isso keywords especificas de cada item, nao o nome
    # da subsecao. "Introducao" e "Primeiros Exemplos" ficam de fora por serem ambiguos (podem
    # ser de Gatilhos tambem) - 2 dos 13 videos da subsecao ficam sem mapear, aceitavel (melhor
    # que incluir Gatilhos por engano).
    ("IFPB", 9, ["plpgsql", "declaracao de parametros", "declaracao de variaveis",
                 "atribuicao de valores", "desvios condicionais", "comandos de repeticao",
                 "comando for", "tipo cursor", "exemplo de utilizacao de cursor"], [10]),
    ("M", 3, ["mastering stored procedures"], [10]),

    # ---- MODULO 11: Transactions, Concorrencia, ACID ----
    # IFPB nao tem capitulo de transacoes/ACID - confirmado, nao fabricar (so M cobre).
    ("M", 3, ["concurrency in sql", "understanding acid properties"], [11]),

    # ---- MODULO 12: Modelagem (MER, Modelo Relacional, Normalizacao, Algebra Relacional) ----
    # IFPB exclusivo - confirmado pela ementa (caps 2-7, ~70 videos de teoria pura).
    ("IFPB", 2, None, [12]),   # O modelo entidade-relacionamento
    ("IFPB", 3, None, [12]),   # O modelo entidade-relacionamento estendido
    ("IFPB", 4, None, [12]),   # O modelo relacional
    ("IFPB", 5, None, [12]),   # Mapeamento MER-Relacional
    ("IFPB", 6, None, [12]),   # Dependencia Funcional e Normalizacao
    ("IFPB", 7, None, [12]),   # Algebra Relacional (resto do capitulo, fora dos itens de juncao ja mapeados p/ modulo 5)

    # ---- MODULO 13: Projetos aplicados (estudos de caso end-to-end) ----
    # RW (Real-World SQL Projects) - curso inteiro E exatamente isso, os 5 case studies.
    ("RW", 2, None, [13]),  # Case Study 1 - IPL Teams Analysis
    ("RW", 3, None, [13]),  # Case Study 2 - T20I Cricket Matches Analysis
    ("RW", 4, None, [13]),  # Case Study 3 - Flight Data Analysis
    ("RW", 5, None, [13]),  # Case Study 4 - Hospital Data Analysis
    ("RW", 6, None, [13]),  # Case Study 5 - Superstore Data Analysis
    ("RW", 7, None, [13]),  # Summary
]

CURSOS_SQL = {
    "I": {
        "canal_id": 2144844308,
        "nome": "SQL Impressionador-Hashtag-2023",
        "ementa": "2144844308_SQL_Impressionador_Hashtag_2023.md",
        "pasta": "CURSO_SQL_01_Impressionador_MySQL",
        "padrao_cap": r"^(\d{1,2})\.\s+(.+?)(?:\s+-\s+Indexado.*)?$",
    },
    "IFPB": {
        "canal_id": 1871064487,
        "nome": "Banco de Dados Relacional SQL-IFPB-2020",
        "ementa": "1871064487_Banco_de_Dados_Relacional_SQL_IFPB_2020.md",
        "pasta": "CURSO_SQL_02_IFPB",
        "padrao_cap": r"^(\d{1,2})\.\s+(.+)$",
    },
    "M": {
        "canal_id": 3612618267,
        "nome": "Master Modern SQL and PostgreSQL with Vibe Coding and AI",
        "ementa": "3612618267_Master_Modern_SQL_and_PostgreSQL_with_Vibe_Coding_and_AI.md",
        "pasta": "CURSO_SQL_03_Master_Modern_SQL",
        "padrao_cap": r"^(\d{1,2})\s*-\s*(.+)$",
    },
    "RW": {
        "canal_id": 3545157609,
        "nome": "Real-World SQL Projects - 5 Case Studies",
        "ementa": "3545157609_Real_World_SQL_Projects_5_Case_Studies.md",
        "pasta": "CURSO_SQL_04_Real_World_Projects",
        "padrao_cap": r"^(\d{1,2})\s*-\s*(.+)$",
    },
    "E": {
        "canal_id": 3281734446,
        "nome": "Python and SQL Essentials for Data, AI - ML",
        "ementa": "3281734446_Python_and_SQL_Essentials_for_Data_AI_ML.md",
        "pasta": "CURSO_SQL_05_Python_SQL_Essentials",
        "padrao_cap": r"^(\d{1,2})\s*-\s*(.+)$",
    },
    "B": {
        "canal_id": 3601747280,
        "nome": "The Complete SQL and Power BI Bootcamp",
        "ementa": "3601747280_The_Complete_SQL_and_Power_BI_Bootcamp.md",
        "pasta": "CURSO_SQL_06_Bootcamp_Power_BI",
        "padrao_cap": r"^(\d{1,2})\s*-\s*(.+)$",
    },
}


def aplicar_regras(curso_sigla, cap_num, titulo, regras):
    t = norm(titulo)
    for sigla, cap, chaves, modulos in regras:
        if sigla != curso_sigla or cap != cap_num:
            continue
        if chaves is None:
            return modulos
        if any(norm(k) in t for k in chaves):
            return modulos
    return None  # nenhuma regra -> fora do escopo dos modulos mapeados


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("subarea", choices=["excel", "sql"])
    ap.add_argument("--modulos", required=True, help="ex: 1,2,3")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    alvo = {int(x) for x in args.modulos.split(",")}
    cursos, regras = {
        "excel": (CURSOS_EXCEL, REGRAS_EXCEL),
        "sql": (CURSOS_SQL, REGRAS_SQL),
    }[args.subarea]
    ementas_dir = TRANSCRICOES / "LINGUAGENS" / "EMENTAS"

    videos = OrderedDict()   # (sigla, msg_id) -> registro
    sem_regra = []

    for sigla, cfg in cursos.items():
        arq = ementas_dir / cfg["ementa"]
        if not arq.exists():
            # tolera nome truncado pelo slug
            cands = list(ementas_dir.glob(f"{cfg['canal_id']}_*.md"))
            if not cands:
                sys.exit(f"ERRO: ementa de {sigla} nao encontrada ({cfg['ementa']}). Rode 34_ementa_subarea.py primeiro.")
            arq = cands[0]

        for msg_id, cap_num, titulo in parse_ementa(arq, cfg["padrao_cap"]):
            if cap_num is None:
                continue
            mods = aplicar_regras(sigla, cap_num, titulo, regras)
            if mods is None:
                sem_regra.append((sigla, cap_num, titulo))
                continue
            mods_no_alvo = sorted(set(mods) & alvo)
            if not mods_no_alvo:
                continue
            videos[(sigla, msg_id)] = {
                "curso": sigla,
                "canal_id": cfg["canal_id"],
                "msg_id": msg_id,
                "capitulo": cap_num,
                "titulo": titulo,
                "modulos": mods_no_alvo,
                "modulos_completos": sorted(set(mods)),
                "pasta": cfg["pasta"],
            }

    # ---- relatorio ----
    por_modulo = {m: [] for m in sorted(alvo)}
    for v in videos.values():
        for m in v["modulos"]:
            por_modulo[m].append(v)

    print(f"\nMAPA DE MODULOS — {args.subarea} — modulos {sorted(alvo)}")
    print("=" * 78)
    for m in sorted(alvo):
        print(f"\nMODULO {m}: {len(por_modulo[m])} videos")
        for sigla in cursos:
            n = sum(1 for v in por_modulo[m] if v["curso"] == sigla)
            if n:
                print(f"    {sigla} ({cursos[sigla]['nome'][:42]}): {n}")
    print("\n" + "-" * 78)
    print(f"TOTAL DE VIDEOS A TRANSCREVER (uniao, sem repetir): {len(videos)}")
    multi = [v for v in videos.values() if len(v["modulos"]) > 1]
    if multi:
        print(f"  dos quais {len(multi)} servem mais de um modulo:")
        for v in multi:
            print(f"    [{v['curso']}] cap {v['capitulo']:02d} msg {v['msg_id']} -> modulos {v['modulos']}  {v['titulo'][:44]}")

    if args.dry_run:
        print(f"\n(dry-run: {len(sem_regra)} videos sem regra, fora dos modulos mapeados — normal)")
        return

    saida = TRANSCRICOES / "LINGUAGENS" / "UNIFICADO" / f"MAPA_MODULOS_{args.subarea}.yaml"
    saida.parent.mkdir(parents=True, exist_ok=True)
    doc = {
        "subarea": args.subarea,
        "modulos_mapeados": sorted(alvo),
        "gerado_por": "src/scan/35_mapa_modulos.py",
        "fonte_pedagogica": f"TRANSCRICOES/LINGUAGENS/UNIFICADO/GRADE_{args.subarea}.md",
        "total_videos": len(videos),
        "cursos": {s: {"canal_id": c["canal_id"], "nome": c["nome"], "pasta": c["pasta"]} for s, c in cursos.items()},
        "videos": list(videos.values()),
    }
    saida.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
    print(f"\nMapa escrito: {saida}")


if __name__ == "__main__":
    main()
