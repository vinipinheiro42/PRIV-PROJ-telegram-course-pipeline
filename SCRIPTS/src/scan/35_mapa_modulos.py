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
    ap.add_argument("subarea", choices=["excel"])
    ap.add_argument("--modulos", required=True, help="ex: 1,2,3")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    alvo = {int(x) for x in args.modulos.split(",")}
    cursos, regras = CURSOS_EXCEL, REGRAS_EXCEL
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
        "fonte_pedagogica": "TRANSCRICOES/LINGUAGENS/UNIFICADO/GRADE_excel.md",
        "total_videos": len(videos),
        "cursos": {s: {"canal_id": c["canal_id"], "nome": c["nome"], "pasta": c["pasta"]} for s, c in cursos.items()},
        "videos": list(videos.values()),
    }
    saida.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
    print(f"\nMapa escrito: {saida}")


if __name__ == "__main__":
    main()
