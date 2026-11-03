"""
Etapa 4.5 do workflow (io_schemas/telegram_transcricao_unificacao.yaml) — EMENTA DE SUBAREA.

Le os TITULOS dos videos de TODOS os cursos ativos de uma subarea e escreve uma ementa por
curso + um indice consolidado. NAO baixa video, NAO roda Whisper — so le mensagens.

Existe porque `05_indice_canal.py` e `16_escanear_ementa_dados.py` tem canal HARDCODED e nao
servem para "rode a ementa da subarea X". Este e o script reutilizavel da etapa 4.5.

Contrato (areas.yaml > contrato_unificacao): unidade de trabalho = SUBAREA x MODULO, sem cap
de "top N". Entram TODOS os canais listados na subarea, menos os que estao em `descartados`.

Uso:
    python 34_ementa_subarea.py <area> <subarea>
    python 34_ementa_subarea.py linguagens excel
    python 34_ementa_subarea.py linguagens sql --limit 800

Saida:
    TRANSCRICOES/<AREA>/EMENTAS/<id>_<slug>.md   (uma ementa por curso)
    TRANSCRICOES/<AREA>/EMENTAS/_INDICE.md       (consolidado, base para montar a GRADE)
"""

import os
import re
import sys
import asyncio
import argparse
import unicodedata
from pathlib import Path

import yaml
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument

RAIZ_SCRIPTS = Path(__file__).resolve().parents[2]      # .../05_TELEGRAM_PIPELINE/SCRIPTS
RAIZ_REPO = RAIZ_SCRIPTS.parent                          # .../05_TELEGRAM_PIPELINE
AREAS_YAML = RAIZ_SCRIPTS / "config" / "areas.yaml"
SESSIONS_DIR = RAIZ_SCRIPTS / "sessions"
TRANSCRICOES = RAIZ_REPO / "TRANSCRICOES"

# Sessao Telethon.
# O IDEAL e uma sessao dedicada de scan (`bit42_scan`), separada da usada por transcribe/,
# porque duas conexoes na MESMA sessao geram "wrong session ID" e podem travar o pipeline
# ativo — foi o padrao do incidente de 2026-09-02.
# Na pratica, hoje so existe `bit42_mod1.session`: criar sessao nova exige login interativo
# (telefone + codigo), que o Claude nao consegue fazer. Entao o default e a sessao existente,
# e a regra passa a ser operacional: NAO rodar este script enquanto houver transcricao ativa.
# Checar antes:  tasklist /FI "IMAGENAME eq python*"
SESSION_DEFAULT = "bit42_mod1"

# .env vive na RAIZ DO REPO (05_TELEGRAM_PIPELINE/.env), nao em SCRIPTS/.
load_dotenv(RAIZ_REPO / ".env")
load_dotenv(RAIZ_SCRIPTS / ".env")
load_dotenv()


def slug(texto: str) -> str:
    """Nome de arquivo seguro a partir do nome do canal."""
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    t = re.sub(r"[^\w\s-]", "", t).strip()
    t = re.sub(r"[\s_-]+", "_", t)
    return t[:60].strip("_") or "sem_nome"


def carregar_cursos(area: str, subarea: str):
    """Devolve (lista_de_cursos_ativos, lista_de_descartados) da subarea."""
    with open(AREAS_YAML, encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh)

    areas = cfg.get("areas", {})
    if area not in areas:
        sys.exit(f"ERRO: area '{area}' nao existe em areas.yaml. Disponiveis: {sorted(areas)}")

    subareas = areas[area].get("subareas") or {}
    if subarea not in subareas:
        sys.exit(
            f"ERRO: subarea '{subarea}' nao existe na area '{area}'. "
            f"Disponiveis: {sorted(subareas)}"
        )

    bloco = subareas[subarea] or {}
    ativos = list(bloco.get("canais") or [])
    descartados = list(bloco.get("descartados") or [])

    # Canais marcados para escanear antes de decidir entram na ementa (e justamente pra isso
    # que a ementa serve), mas ficam sinalizados no relatorio.
    return ativos, descartados


async def ementa_de_canal(client, canal_id: int, limite: int):
    """Le os titulos dos videos de um canal, em ordem cronologica."""
    videos = []
    total_msgs = 0
    async for msg in client.iter_messages(canal_id, limit=limite):
        total_msgs += 1
        if not msg.media or not isinstance(msg.media, MessageMediaDocument):
            continue
        doc = msg.media.document
        if not getattr(doc, "mime_type", "").startswith("video/"):
            continue
        titulo = (msg.text or "").strip().replace("\n", " | ")
        videos.append(
            {
                "msg_id": msg.id,
                "titulo": titulo or "(sem titulo na mensagem)",
                "mb": round(doc.size / 1024 / 1024, 1),
                "data": msg.date.strftime("%Y-%m-%d") if msg.date else "",
            }
        )
    videos.reverse()  # mais antigo primeiro = ordem do curso
    return videos, total_msgs


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("area")
    ap.add_argument("subarea")
    ap.add_argument("--limit", type=int, default=1000, help="mensagens lidas por canal")
    ap.add_argument(
        "--session",
        default=SESSION_DEFAULT,
        help=f"sessao Telethon em SCRIPTS/sessions/ (default: {SESSION_DEFAULT})",
    )
    args = ap.parse_args()

    sess_file = SESSIONS_DIR / f"{args.session}.session"
    if not sess_file.exists():
        sys.exit(
            f"ERRO: sessao '{args.session}' nao existe em {SESSIONS_DIR}.\n"
            f"Sessoes disponiveis: {[p.stem for p in SESSIONS_DIR.glob('*.session')] or 'nenhuma'}\n"
            "Criar sessao nova exige login interativo (telefone + codigo) - tem que ser o Luiz."
        )
    if (SESSIONS_DIR / f"{args.session}.session-journal").exists():
        print(
            f"AVISO: existe {args.session}.session-journal orfao (sobra de processo morto a forca).\n"
            "       Se der 'database is locked', e lock transitorio do SQLite - resolve sozinho\n"
            "       quando nenhum processo estiver segurando o arquivo."
        )

    ativos, descartados = carregar_cursos(args.area, args.subarea)
    if not ativos:
        sys.exit(f"Subarea '{args.area}/{args.subarea}' nao tem canais ativos.")

    dest = TRANSCRICOES / args.area.upper() / "EMENTAS"
    dest.mkdir(parents=True, exist_ok=True)

    print(f"\nEMENTA — {args.area}/{args.subarea}")
    print(f"  cursos ativos     : {len(ativos)}")
    print(f"  descartados (fora): {len(descartados)}")
    print(f"  destino           : {dest}")
    print(f"  sessao            : {args.session}")
    print("-" * 78)

    api_id = os.getenv("TELEGRAM_API_ID")
    api_hash = os.getenv("TELEGRAM_API_HASH")
    if not api_id or not api_hash:
        sys.exit("ERRO: TELEGRAM_API_ID / TELEGRAM_API_HASH ausentes no .env")

    indice = [
        f"# Ementas — {args.area}/{args.subarea}",
        "",
        "> Gerado por `src/scan/34_ementa_subarea.py` (etapa 4.5 do workflow).",
        "> Base para montar `UNIFICADO/GRADE_<subarea>.md` — o esqueleto TOPICO/SUBTOPICO",
        "> unificado sai daqui, ANTES de transcrever.",
        "",
        f"- Cursos ativos: **{len(ativos)}**",
        f"- Descartados (nao entram): **{len(descartados)}**",
        "",
        "| # | Curso | Canal ID | Vídeos | Ementa |",
        "|---|---|---|---|---|",
    ]

    resultados = []
    async with TelegramClient(str(SESSIONS_DIR / args.session), int(api_id), api_hash) as client:
        for i, curso in enumerate(ativos, 1):
            cid = curso["id"]
            nome = curso.get("nome", str(cid))
            marca = " [A ESCANEAR]" if curso.get("status", "").startswith("escanear") else ""
            print(f"[{i}/{len(ativos)}] {nome[:58]}{marca}")

            try:
                videos, total_msgs = await ementa_de_canal(client, cid, args.limit)
            except Exception as exc:  # canal inacessivel, banido, saiu, etc.
                print(f"    FALHOU: {type(exc).__name__}: {exc}")
                resultados.append({"curso": curso, "erro": f"{type(exc).__name__}: {exc}"})
                indice.append(f"| {i} | {nome} | {cid} | ERRO | — |")
                continue

            truncado = total_msgs >= args.limit
            arq = dest / f"{cid}_{slug(nome)}.md"
            linhas = [
                f"# {nome}",
                "",
                f"- canal_id: `{cid}`",
                f"- videos encontrados: **{len(videos)}**",
                f"- mensagens lidas: {total_msgs} (limite {args.limit})"
                + (" ⚠️ **TRUNCADO — bateu no limite, canal tem mais mensagens que nao foram lidas. Rode de novo com --limit maior.**" if truncado else ""),
                f"- area/subarea: `{args.area}/{args.subarea}`",
            ]
            if truncado:
                print(f"    ⚠️  TRUNCADO: leu exatamente {total_msgs} msgs (== limite). Rode com --limit maior — as mensagens mais antigas (inicio do curso) provavelmente ficaram de fora.")
            if curso.get("observacao"):
                linhas.append(f"- observacao (areas.yaml): {curso['observacao']}")
            if curso.get("status"):
                linhas.append(f"- status (areas.yaml): {curso['status']}")
            linhas += ["", "## Ementa (ordem cronologica = ordem do curso)", ""]
            for n, v in enumerate(videos, 1):
                linhas.append(f"{n:>3}. [{v['data']}] {v['titulo']}  _({v['mb']}MB, msg {v['msg_id']})_")
            if not videos:
                linhas.append("_Nenhum video encontrado no limite lido._")

            arq.write_text("\n".join(linhas) + "\n", encoding="utf-8")
            print(f"    {len(videos)} videos -> {arq.name}")

            resultados.append({"curso": curso, "videos": len(videos), "arquivo": arq.name})
            indice.append(f"| {i} | {nome} | {cid} | {len(videos)} | `{arq.name}` |")

    if descartados:
        indice += ["", "## Descartados (registrados em areas.yaml, fora da ementa)", ""]
        for d in descartados:
            indice.append(f"- `{d.get('id')}` **{d.get('nome')}** — {d.get('motivo', 'sem motivo registrado')}")

    total_videos = sum(r.get("videos", 0) for r in resultados)
    erros = [r for r in resultados if "erro" in r]
    indice += [
        "",
        "## Próximo passo (etapa 4.5, passos 2-4)",
        "",
        "1. Ler as ementas lado a lado e escrever `_AVALIACAO.md`: duplicidade real "
        "(mesmo curso, id diferente), ranking de qualidade/profundidade, cursos que cobrem "
        "só um recorte.",
        "2. Montar `UNIFICADO/GRADE_<subarea>.md` — esqueleto TOPICO/SUBTOPICO somando os "
        "subtópicos de TODAS as ementas, cada um com a lista de quais cursos o cobrem.",
        "3. Revisar a grade procurando salto pedagógico e inserir o subtópico faltante "
        "marcado como `⚠️ gap-fill` (origem obrigatória).",
        "4. Só então transcrever o módulo 1 de todos os cursos.",
        "",
        f"**Total: {total_videos} vídeos em {len(ativos)} cursos.**"
        + (f" {len(erros)} canal(is) com erro." if erros else ""),
    ]

    (dest / "_INDICE.md").write_text("\n".join(indice) + "\n", encoding="utf-8")

    print("-" * 78)
    print(f"OK: {total_videos} videos em {len(ativos)} cursos.")
    if erros:
        print(f"ATENCAO: {len(erros)} canal(is) falharam:")
        for r in erros:
            print(f"  - {r['curso'].get('nome')}: {r['erro']}")
    print(f"Indice: {dest / '_INDICE.md'}")


if __name__ == "__main__":
    asyncio.run(main())
