"""
Escaneia os canais do Passo 1 (Excel) + canais de referência (Asimov, DSA)
para identificar os primeiros vídeos/aulas de cada um.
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

CANAIS = [
    # Excel — Passo 1
    {"id": 1914583658,  "tag": "Excel",  "nome": "Curso Completo de Excel"},
    {"id": 1399686813,  "tag": "Excel",  "nome": "O Curso Completo Microsoft Excel - Joao Paulo de Lira"},
    {"id": 1919229525,  "tag": "Excel",  "nome": "Excel Basico a Avancado - DataB-2023"},
    {"id": 1662215873,  "tag": "Excel",  "nome": "Excel do Básico ao Avançado - Fórmulas Macros VBA"},
    # SQL — Passo 2 (já mapeamos para depois)
    {"id": 2144844308,  "tag": "SQL",    "nome": "SQL Impressionador - Hashtag"},
    {"id": 3601747280,  "tag": "SQL",    "nome": "The Complete SQL and Power BI Bootcamp"},
    # Python dados — Passo 3
    {"id": 3865689992,  "tag": "Python", "nome": "Python para Análise de Dados - Bruce Fonseca"},
    {"id": 1774196675,  "tag": "Python", "nome": "Python e Pandas - Tratamento de Dados"},
    # Referência — Asimov e DSA (para complementar e deduplicar)
    {"id": 3810612695,  "tag": "Asimov", "nome": "Formação Analista de Dados - Asimov"},
    {"id": 2173671489,  "tag": "Asimov", "nome": "Asimov Academy 2024"},
    {"id": 1719486722,  "tag": "DSA",    "nome": "Formacao IA Data Science Academy 2019"},
    {"id": 2288042135,  "tag": "DSA",    "nome": "DSA - Augusto Galego"},
]

async def escanear(client, canal, limite=60):
    print(f"\n{'═'*65}")
    print(f"[{canal['tag']}] {canal['nome']}")
    print(f"{'═'*65}")

    videos = []
    try:
        async for msg in client.iter_messages(canal["id"], limit=limite):
            if not msg.media or not isinstance(msg.media, MessageMediaDocument):
                continue
            doc = msg.media.document
            if not getattr(doc, "mime_type", "").startswith("video/"):
                continue
            titulo = (msg.text or "").strip().replace("\n", " | ")[:100]
            size_mb = doc.size / 1024 / 1024
            videos.append((msg.id, size_mb, titulo))

        videos.reverse()  # ordem cronológica

        if not videos:
            print("  ⚠️  Nenhum vídeo encontrado (pode ser texto/links).")
            return

        print(f"  Total de vídeos: {len(videos)} | Primeiros 10:\n")
        for i, (mid, mb, titulo) in enumerate(videos[:10], 1):
            print(f"  {i:>2}. [{mb:>5.0f}MB] {titulo[:60]}")

    except Exception as e:
        print(f"  ❌ Erro: {e}")

async def main():
    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        print("\n🔍 Escaneando canais — Passo 1: Analista de Dados\n")
        for canal in CANAIS:
            await escanear(client, canal)
    print("\n✅ Pronto.")

asyncio.run(main())
