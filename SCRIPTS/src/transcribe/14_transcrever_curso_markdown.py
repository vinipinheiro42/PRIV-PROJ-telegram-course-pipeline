"""
Transcricao de curso completo -> Markdown
------------------------------------------
Baixa todos os videos (Telegram nativo + links YouTube) de uma lista de canais,
transcreve com faster-whisper (CPU) e concatena tudo em um unico markdown:

    PESSOAL/TRANSCRICAO/<NOME_CURSO>/transcricao_do_curso_completo.md

Uso:
    python 14_transcrever_curso_markdown.py
"""

import os
import re
import sys
import asyncio
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

SAIDA_BASE = Path(r"C:\Users\luiz.pinheiro\Desktop\VINI\PESSOAL\TRANSCRICAO")
MODELO_WHISPER = "base"

# Lista de canais a processar: (canal_id, nome_curso)
CANAIS = [
    (2104191689, "Do Zero ao Whatsapp - Integracao com ChatGPT - Reginaldo Santos"),
    (3465984959, "Intro to LLM Security - OWASP Top 10 for LLM"),
]


def slug(nome: str) -> str:
    s = re.sub(r"[^\w\s-]", "", nome, flags=re.UNICODE).strip()
    s = re.sub(r"[\s-]+", "_", s)
    return s[:80]


def transcrever(caminho_video: str, model) -> str:
    segments, info = model.transcribe(str(caminho_video), beam_size=5)
    texto = " ".join(seg.text.strip() for seg in segments)
    return texto.strip()


async def baixar_videos_canal(client, canal_id: int, pasta_temp: Path, limite: int = 300):
    from telethon.tl.types import MessageMediaDocument
    import mimetypes

    videos = []
    async for msg in client.iter_messages(canal_id, limit=limite):
        if not msg.media:
            continue
        if isinstance(msg.media, MessageMediaDocument):
            doc = msg.media.document
            mime = getattr(doc, "mime_type", "") or ""
            if not mime.startswith("video/"):
                continue
            titulo = (msg.text or f"video_{msg.id}")[:80].strip()
            titulo = re.sub(r'[\\/*?:"<>|]', "", titulo) or f"video_{msg.id}"
            ext = mimetypes.guess_extension(mime) or ".mp4"
            caminho = pasta_temp / f"{msg.id}{ext}"
            print(f"  baixando: {titulo[:60]}")
            await client.download_media(msg, file=str(caminho))
            videos.append((caminho, titulo, msg.id, msg.date))
    videos.sort(key=lambda v: v[3])
    return videos


async def baixar_youtube_canal(client, canal_id: int, pasta_temp: Path, limite: int = 300):
    import subprocess

    yt_pattern = re.compile(r'(https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)[\w\-_]+)')
    videos = []
    if not shutil.which("ffmpeg"):
        print("  aviso: ffmpeg nao encontrado - pulando extracao de links YouTube")
        return videos

    async for msg in client.iter_messages(canal_id, limit=limite):
        if not msg.text:
            continue
        for url in yt_pattern.findall(msg.text):
            titulo = msg.text[:80].strip()
            titulo = re.sub(r'[\\/*?:"<>|]', "", titulo) or f"yt_{msg.id}"
            caminho = pasta_temp / f"yt_{msg.id}.mp3"
            result = subprocess.run(
                ["yt-dlp", "-x", "--audio-format", "mp3", "-o", str(caminho), url],
                capture_output=True, text=True,
            )
            if result.returncode == 0 and caminho.exists():
                videos.append((caminho, titulo, msg.id, msg.date))
            else:
                print(f"  falhou youtube: {url}")
    videos.sort(key=lambda v: v[3])
    return videos


def _carregar_progresso(pasta_saida: Path) -> dict:
    import json
    arq = pasta_saida / "_progresso.json"
    if arq.exists():
        return json.loads(arq.read_text(encoding="utf-8"))
    return {"processados": []}


def _salvar_progresso(pasta_saida: Path, progresso: dict):
    import json
    arq = pasta_saida / "_progresso.json"
    arq.write_text(json.dumps(progresso, ensure_ascii=False, indent=1), encoding="utf-8")


async def processar_canal(client, canal_id: int, nome_curso: str, model):
    pasta_saida = SAIDA_BASE / slug(nome_curso)
    pasta_saida.mkdir(parents=True, exist_ok=True)
    arquivo_md = pasta_saida / "transcricao_do_curso_completo.md"

    progresso = _carregar_progresso(pasta_saida)
    ja_feitos = set(progresso["processados"])

    if not arquivo_md.exists():
        arquivo_md.write_text(
            f"# {nome_curso}\n\n**Canal Telegram ID:** {canal_id}\n"
            f"**Iniciado em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n",
            encoding="utf-8",
        )

    pasta_temp = Path(tempfile.mkdtemp(prefix="transc_"))
    print(f"\n{'='*70}\nCURSO: {nome_curso}  ({len(ja_feitos)} aulas ja feitas)\n{'='*70}")

    try:
        videos_tg = await baixar_videos_canal(client, canal_id, pasta_temp)
        videos_yt = await baixar_youtube_canal(client, canal_id, pasta_temp)
        todos = videos_tg + videos_yt

        if not todos:
            print("  nenhum video encontrado.")
            return False

        contador = len(ja_feitos)
        for caminho, titulo, msg_id, data in todos:
            if msg_id in ja_feitos:
                caminho.unlink(missing_ok=True)
                continue

            contador += 1
            print(f"\n[{contador}/{len(todos)}] {titulo[:60]}")
            try:
                texto = transcrever(caminho, model)
            except Exception as e:
                print(f"  erro na transcricao: {e}")
                texto = f"_(falha na transcricao: {e})_"

            with open(arquivo_md, "a", encoding="utf-8") as f:
                f.write(f"\n## Aula {contador:02d} — {titulo}\n\n{texto}\n")

            caminho.unlink(missing_ok=True)
            ja_feitos.add(msg_id)
            progresso["processados"] = list(ja_feitos)
            _salvar_progresso(pasta_saida, progresso)

        print(f"\nsalvo (incremental): {arquivo_md}")
        return True

    finally:
        shutil.rmtree(pasta_temp, ignore_errors=True)


async def main():
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    print(f"Carregando modelo Whisper '{MODELO_WHISPER}'...")
    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")

    session_path = str(Path(__file__).resolve().parents[2] / "sessions" / "bit42")
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for canal_id, nome_curso in CANAIS:
            try:
                await processar_canal(client, canal_id, nome_curso, model)
            except Exception as e:
                print(f"ERRO no canal {canal_id} ({nome_curso}): {e}")

    print("\nConcluido.")


if __name__ == "__main__":
    asyncio.run(main())
