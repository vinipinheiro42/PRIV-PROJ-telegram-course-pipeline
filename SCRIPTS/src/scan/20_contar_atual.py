import os, asyncio
from pathlib import Path
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

CANAIS = [
    (2104191689, "Do Zero ao Whatsapp"),
    (3465984959, "Intro to LLM Security"),
    (2218696119, "PyTorch Deep Learning Bootcamp"),
    (4302612007, "Claudepro Rafavoss"),
    (3911198720, "Mestre do Claude"),
    (3989579462, "Claude Academy"),
    (4375620164, "Claude Impressionador"),
    (3489711278, "Elite da IA Claude"),
    (3931282956, "ClaudePRO RafaVoss"),
    (3555938361, "Claude Master Class"),
]

async def main():
    async with TelegramClient(str(Path(__file__).resolve().parents[2] / "sessions" / "bit42_scan"), API_ID, API_HASH) as client:
        for cid, nome in CANAIS:
            v=0
            async for msg in client.iter_messages(cid, limit=3000):
                if msg.media and isinstance(msg.media, MessageMediaDocument):
                    mime = getattr(msg.media.document, "mime_type", "") or ""
                    if mime.startswith("video/"):
                        v+=1
            print(v, nome)

asyncio.run(main())
