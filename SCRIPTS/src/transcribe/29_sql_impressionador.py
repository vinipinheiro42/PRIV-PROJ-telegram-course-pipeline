"""
Scan + transcreve os primeiros videos com conteudo real do curso
SQL Impressionador-Hashtag-2023 (canal 2144844308), area ANALISE_DE_DADOS,
prioridade #2 do Top 10.

Salva em TRANSCRICOES/ANALISE_DE_DADOS/CURSO_02_SQL_Impressionador_Hashtag/
"""
import os, re, asyncio, tempfile, shutil, mimetypes
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

REPO = Path(__file__).resolve().parents[2].parent
SAIDA = REPO / "TRANSCRICOES" / "ANALISE_DE_DADOS" / "CURSO_02_SQL_Impressionador_Hashtag"
MODELO_WHISPER = "base"
CANAL_ID = 2144844308
NOME = "SQL Impressionador-Hashtag-2023"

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


async def main():
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")
    session_path = str(REPO / "SCRIPTS" / "sessions" / "bit42_mod1")
    SAIDA.mkdir(parents=True, exist_ok=True)
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        print(f"\n{'='*70}\n{NOME}\n{'='*70}")
        msgs = await videos_ordenados(client, CANAL_ID)
        print(f"  total videos: {len(msgs)}")
        real_encontrados = 0
        max_reais = 3
        for i, msg in enumerate(msgs[:15]):
            if real_encontrados >= max_reais:
                break
            pasta_temp = Path(tempfile.mkdtemp(prefix="sql_impr_"))
            try:
                print(f"  tentando idx{i:02d}...")
                titulo, texto = await baixar_transcrever(client, msg, pasta_temp, model)
                if parece_saudacao(texto):
                    print(f"    -> saudacao, pulando: {titulo[:50]}")
                    continue
                destino = SAIDA / f"modulo_real_idx{i:02d}.md"
                conteudo = (
                    f"# {titulo} — video com conteudo real (indice {i})\n\n"
                    f"**Canal:** {NOME}\n**Canal ID:** {CANAL_ID}\n"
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
    print(f"\nConcluido SQL Impressionador-Hashtag. {real_encontrados} videos reais transcritos.")


if __name__ == "__main__":
    asyncio.run(main())
