"""
Escaneia um canal e mostra o tipo de conteúdo disponível
sem baixar nada. Uso: python 04_escanear_canal.py
"""

import os
import asyncio
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument, MessageMediaWebPage

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

# Canais do Passo 1 — Como o Computador Funciona
CANAIS_PASSO1 = [
    {"id": 2541308986, "nome": "Low Level Academy - ARM Assembly"},
    {"id": 2104867964, "nome": "Formação Técnico em Informática 2.0"},
    {"id": 1538082967, "nome": "Método MW Montagem e Manutenção de Computadores"},
]

async def escanear(client, canal_id, canal_nome, limite=30):
    print(f"\n{'═'*60}")
    print(f"📡 {canal_nome}")
    print(f"{'═'*60}")

    videos_tg, links_yt, textos, outros = 0, 0, 0, 0
    exemplos = []

    try:
        async for msg in client.iter_messages(canal_id, limit=limite):
            texto = msg.text or ""

            if msg.media and isinstance(msg.media, MessageMediaDocument):
                doc = msg.media.document
                mime = getattr(doc, "mime_type", "")
                if mime.startswith("video/"):
                    videos_tg += 1
                    size_mb = doc.size / 1024 / 1024
                    titulo = texto[:60].strip() if texto else f"video_{msg.id}"
                    exemplos.append(f"  🎬 [{size_mb:.0f}MB] {titulo}")
                else:
                    outros += 1

            elif texto and ("youtube.com" in texto or "youtu.be" in texto):
                links_yt += 1
                exemplos.append(f"  📺 [YouTube] {texto[:60].strip()}")

            elif texto and len(texto) > 100:
                textos += 1
                if len(exemplos) < 5:
                    exemplos.append(f"  📝 [Texto] {texto[:70].strip()}...")

            else:
                outros += 1

        print(f"  Vídeos diretos : {videos_tg}")
        print(f"  Links YouTube  : {links_yt}")
        print(f"  Mensagens texto: {textos}")
        print(f"  Outros         : {outros}")
        print(f"\n  Amostra:")
        for ex in exemplos[:8]:
            print(ex)

    except Exception as e:
        print(f"  ❌ Erro ao acessar canal: {e}")

async def main():
    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        print("\n🔍 Escaneando canais do Passo 1 — Como o Computador Funciona\n")
        for canal in CANAIS_PASSO1:
            await escanear(client, canal["id"], canal["nome"])

    print("\n✅ Escaneamento concluído.")

asyncio.run(main())
