"""
Conta quantos videos (midia video/documento) cada canal tem, para as
subareas prioritarias de Dados, e identifica os menores cursos.
"""
import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

CANAIS = {
    "ciencia_dados_ml": [
        (3766160197, "[TRILHA] Data Science & Machine Learning"),
        (2100347755, "Master of Data Science 2023 Friedman"),
        (2689665507, "Engenheiro Machine Learning - DSA [2022]"),
        (3290825750, "Complete Ultimate Job Ready Data Science Course"),
        (1944140146, "Formacao em Ciencia de Dados"),
        (1660295583, "Data Science"),
        (1295137847, "AI and Machine Learning"),
        (1850299859, "Machine Learning com PyCaret - ia expert academy"),
        (1771511977, "Bootcamp Analista de Machine Learning - IGTI"),
        (1794854996, "Como Criar uma Solucao Completa de Data Science"),
        (1869127287, "Formacao Data Science ML - Asimov 2022"),
        (1665985581, "Formacao em Ciencia de Dados - Comunidade D"),
        (1679986766, "MBA Data Science e Analytics - USP ESALQ"),
        (1669277097, "Engenheiro de machine learning - DSA"),
        (2173671489, "Asimov Academy-2024"),
        (1828826123, "Profissao Cientista de Dados"),
        (2225409706, "data-science-Alura-2024"),
    ],
    "sql": [
        (3601747280, "Complete SQL and Power BI Bootcamp"),
        (3545157609, "Real-World SQL Projects - 5 Case Studies"),
        (3281734446, "Python and SQL Essentials for Data AI ML"),
        (3612618267, "Master Modern SQL and PostgreSQL with Vibe Coding and AI"),
        (2773308970, "Query GA4 Data In BigQuery"),
        (2144844308, "SQL Impressionador - Hashtag 2023"),
        (1871064487, "Banco de Dados Relacional SQL - IFPB 2020"),
    ],
    "engenharia_dados": [
        (4316984817, "Bootcamp AI Data Engineer - Engenharia de Dados Academy"),
        (3599275226, "ZerotoMastery - Fundamentals of Apache Spark and PySpark"),
        (2710913879, "Formacao Apache Spark com Python"),
        (1809750611, "Bootcamp Engenharia de Dados Andre Sioneck"),
        (1624813640, "Engenharia de dados"),
        (3965052471, "Jornada de Dados"),
    ],
}


async def contar(client, canal_id, limite=2000):
    videos = 0
    total_msgs = 0
    try:
        async for msg in client.iter_messages(canal_id, limit=limite):
            total_msgs += 1
            if msg.media and isinstance(msg.media, MessageMediaDocument):
                doc = msg.media.document
                mime = getattr(doc, "mime_type", "") or ""
                if mime.startswith("video/"):
                    videos += 1
    except Exception as e:
        return None, None, str(e)
    return videos, total_msgs, None


async def main():
    session_path = str(Path(__file__).resolve().parents[2] / "sessions" / "bit42_scan")
    out = []
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for subarea, canais in CANAIS.items():
            out.append(f"\n{'='*70}\n{subarea}\n{'='*70}")
            resultados = []
            for cid, nome in canais:
                videos, total_msgs, err = await contar(client, cid)
                if err:
                    out.append(f"  ERRO {nome}: {err}")
                    continue
                resultados.append((videos, total_msgs, nome, cid))
            resultados.sort()
            for videos, total_msgs, nome, cid in resultados:
                out.append(f"  {videos:4d} videos | {total_msgs:4d} msgs amostradas | {nome} ({cid})")

    Path("contagem_videos_subarea.txt").write_text("\n".join(out), encoding="utf-8")
    print("salvo")


if __name__ == "__main__":
    asyncio.run(main())
