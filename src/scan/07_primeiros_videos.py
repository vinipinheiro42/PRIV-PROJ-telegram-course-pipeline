"""
Busca os PRIMEIROS vídeos de cada canal (ordem cronológica real).
"""
import os, asyncio
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

CANAIS = [
    {"id": 1914583658,  "tag": "Excel-A",  "nome": "Curso Completo de Excel"},
    {"id": 1662215873,  "tag": "Excel-B",  "nome": "Excel Básico ao Avançado - Fórmulas VBA"},
    {"id": 1919229525,  "tag": "Excel-C",  "nome": "Excel Basico a Avancado - DataB-2023"},
    {"id": 3865689992,  "tag": "Python",   "nome": "Python para Análise de Dados - Bruce Fonseca"},
    {"id": 2173671489,  "tag": "Asimov",   "nome": "Asimov Academy 2024"},
    {"id": 1719486722,  "tag": "DSA",      "nome": "Formacao IA Data Science Academy 2019"},
]

async def primeiros_videos(client, canal, n=10):
    print(f"\n[{canal['tag']}] {canal['nome']}")
    videos = []

    # Busca do início: min_id=1, reverse=True
    async for msg in client.iter_messages(canal["id"], limit=200, reverse=True):
        if not msg.media or not isinstance(msg.media, MessageMediaDocument):
            continue
        doc = msg.media.document
        if not getattr(doc, "mime_type", "").startswith("video/"):
            continue
        titulo = (msg.text or "").strip().replace("\n", " | ")[:100]
        size_mb = doc.size / 1024 / 1024
        videos.append((msg.id, size_mb, titulo))
        if len(videos) >= n:
            break

    if not videos:
        print("  ⚠️  Sem vídeos nos primeiros 200 msgs")
        return

    for i, (mid, mb, titulo) in enumerate(videos, 1):
        print(f"  {i:>2}. [{mb:>5.0f}MB] {titulo[:65]}")

async def main():
    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        print("\n🔍 Primeiros vídeos de cada canal (do início)\n")
        for c in CANAIS:
            await primeiros_videos(client, c)
    print("\n✅ Pronto.")

asyncio.run(main())
