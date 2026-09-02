"""
ETAPA DE MATERIA-PRIMA (nao produz notebook nem faz comparacao entre cursos). Baixa e
transcreve, curso por curso, os cursos priorizados da area LINGUAGENS (Top 10, apos o split
2026-08-26): SQL Impressionador-Hashtag-2023, Banco de Dados Relacional SQL-IFPB-2020, Python
and SQL Essentials for Data/AI/ML, Master Modern SQL and PostgreSQL.

Resume automatico: pula qualquer indice cujo arquivo de destino ja existe (permite matar e
relancar sem perder progresso).
Salva em TRANSCRICOES/LINGUAGENS/CURSO_NN_.../modulo_real_idxNN.md

PROXIMO PASSO (manual, fora deste script): ler o conteudo de todos os cursos transcritos,
deduplicar/fundir explicacoes repetidas e escrever
TRANSCRICOES/LINGUAGENS/UNIFICADO/SINTESE_<nome>.md — so entao rodar
FORMACOES/rebuild_area_notebook.py para gerar o .ipynb unico da area (ja feito para SQL: ver
SINTESE_SQL.md e LINGUAGENS_unificado.ipynb). Ver docs/WORKFLOW_UNIFICACAO.md.
"""
import os, asyncio, tempfile, shutil, mimetypes
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

REPO = Path(__file__).resolve().parents[2].parent
MODELO_WHISPER = "base"

CURSOS = [
    {
        "canal_id": 2144844308,
        "nome": "SQL Impressionador-Hashtag-2023",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_02_SQL_Impressionador_Hashtag",
        "max_reais": 10,
    },
    {
        "canal_id": 1871064487,
        "nome": "Banco de Dados Relacional SQL-IFPB-2020",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_03_Banco_Dados_Relacional_IFPB",
        "max_reais": 10,
    },
    {
        "canal_id": 3281734446,
        "nome": "Python and SQL Essentials for Data, AI - ML",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_04_Python_SQL_Essentials",
        "max_reais": 10,
    },
    {
        "canal_id": 3612618267,
        "nome": "Master Modern SQL and PostgreSQL with Vibe Coding and AI",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_05_Master_Modern_SQL_PostgreSQL",
        "max_reais": 10,
    },
    {
        "canal_id": 3545157609,
        "nome": "Real-World SQL Projects - 5 Case Studies",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_06_Real_World_SQL_Projects",
        "max_reais": 10,
    },
]

GREETING_MARKERS = [
    "seja muito bem-vindo", "seja bem-vindo", "welcome to the course", "welcome to a complet",
    "muito bem-vindo", "sejam muito bem-vindos", "fala galera, sejam", "seja muito bem vindo",
    "seja muito bem vinda", "welcome to",
]


def parece_saudacao(texto: str) -> bool:
    t = texto.lower()[:400]
    return any(m in t for m in GREETING_MARKERS) and len(texto) < 900


async def videos_ordenados(client, canal_id, limite=3000):
    from telethon.tl.types import MessageMediaDocument
    msgs = []
    async for msg in client.iter_messages(canal_id, limit=limite):
        if msg.media and isinstance(msg.media, MessageMediaDocument):
            mime = getattr(msg.media.document, "mime_type", "") or ""
            if mime.startswith("video/"):
                msgs.append(msg)
    msgs.sort(key=lambda m: m.date)
    return msgs


async def baixar_transcrever(client, msg, pasta_temp, model):
    titulo = (msg.text or f"video_{msg.id}")[:100].strip().replace("\n", " ")
    ext = mimetypes.guess_extension(getattr(msg.media.document, "mime_type", "") or "") or ".mp4"
    caminho = pasta_temp / f"{msg.id}{ext}"
    await client.download_media(msg, file=str(caminho))
    segments, info = model.transcribe(str(caminho), beam_size=5)
    texto = " ".join(seg.text.strip() for seg in segments)
    caminho.unlink(missing_ok=True)
    return titulo, texto


async def processar_curso(client, model, curso):
    canal_id = curso["canal_id"]
    nome = curso["nome"]
    saida = curso["pasta"]
    max_reais = curso["max_reais"]
    saida.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*70}\n{nome}\n{'='*70}")
    ja_existentes = sorted(saida.glob("modulo_real_idx*.md"))
    real_encontrados = len(ja_existentes)
    print(f"  ja existentes: {real_encontrados} ({[p.name for p in ja_existentes]})")
    if real_encontrados >= max_reais:
        print(f"  ja atingiu max_reais={max_reais}, pulando canal.")
        return

    msgs = await videos_ordenados(client, canal_id)
    print(f"  total videos no canal: {len(msgs)}")

    for i, msg in enumerate(msgs[:40]):
        if real_encontrados >= max_reais:
            break
        destino = saida / f"modulo_real_idx{i:02d}.md"
        if destino.exists():
            continue
        pasta_temp = Path(tempfile.mkdtemp(prefix="ling_sql_"))
        try:
            print(f"  tentando idx{i:02d}...")
            titulo, texto = await baixar_transcrever(client, msg, pasta_temp, model)
            if parece_saudacao(texto):
                print(f"    -> saudacao, pulando: {titulo[:50]}")
                continue
            conteudo = (
                f"# {titulo} — video com conteudo real (indice {i})\n\n"
                f"**Canal:** {nome}\n**Canal ID:** {canal_id}\n"
                f"**Transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n\n"
                + texto + "\n"
            )
            destino.write_text(conteudo, encoding="utf-8")
            print(f"    salvo: {destino}")
            real_encontrados += 1
        except Exception as e:
            print(f"    ERRO idx{i:02d}: {e}")
        finally:
            shutil.rmtree(pasta_temp, ignore_errors=True)

    print(f"Concluido {nome}. {real_encontrados} videos reais no total.")


async def main():
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")
    session_path = str(REPO / "SCRIPTS" / "sessions" / "bit42_mod1")
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for curso in CURSOS:
            await processar_curso(client, model, curso)
    print("\nTop 10 Linguagens — rodada concluida.")


if __name__ == "__main__":
    asyncio.run(main())
