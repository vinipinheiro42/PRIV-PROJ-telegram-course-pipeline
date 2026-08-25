"""
Lê TODAS as mensagens de um canal e monta o índice completo de vídeos.
"""
import os, asyncio, re
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

CANAL_ID   = 2541308986
CANAL_NOME = "Low Level Academy - ARM Assembly"

async def main():
    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        print(f"\n📋 Índice completo: {CANAL_NOME}\n")
        videos = []

        async for msg in client.iter_messages(CANAL_ID, limit=500):
            if not msg.media:
                continue
            if not isinstance(msg.media, MessageMediaDocument):
                continue
            doc = msg.media.document
            if not getattr(doc, "mime_type", "").startswith("video/"):
                continue

            titulo = (msg.text or "").strip()[:120]
            titulo = titulo.replace("\n", " | ")
            size_mb = doc.size / 1024 / 1024
            videos.append((msg.id, size_mb, titulo))

        videos.reverse()   # ordem cronológica (mais antigo primeiro)

        print(f"{'#':>3}  {'ID':>12}  {'MB':>6}  Título")
        print("─" * 80)
        for i, (mid, mb, titulo) in enumerate(videos, 1):
            print(f"{i:>3}  {mid:>12}  {mb:>5.0f}MB  {titulo[:55]}")

        print(f"\nTotal: {len(videos)} vídeos")

        # Salva índice
        with open("indice_lowlevel.txt", "w", encoding="utf-8") as f:
            f.write(f"Canal: {CANAL_NOME}\n")
            f.write(f"Total: {len(videos)} vídeos\n\n")
            for i, (mid, mb, titulo) in enumerate(videos, 1):
                f.write(f"{i:>3}. [ID:{mid}] [{mb:.0f}MB] {titulo}\n")

        print("Índice salvo em indice_lowlevel.txt")

asyncio.run(main())
