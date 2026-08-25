"""
Escaneia (sem baixar video) mensagens de texto dos canais "nao classificaveis
por nome" da categoria Dados/IA, para fechar a subcategorizacao.
"""

import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from telethon import TelegramClient

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

CANAIS = [
    (2173671489, "Asimov Academy-2024"),
    (2431442512, "#n5 Preditiva"),
    (3649426565, "#10 MBA em Engenharia de Software com IA - Full Cycle"),
    (3959516273, "Comunidade Data Driven"),
    (1897390514, "Venito Gules Data Mundo"),
    (1295137847, "AI and Machine Learning"),
    (1758893027, "Hashtag Treinamentos - @DevWorldHub"),
    (1828826123, "Profissao Cientista de Dados"),
    (3965052471, "Jornada de Dados"),
    (2451092925, "ASIMOV NEWS - EXTRAINDO NOTICIAS EM TEMPO REAL DA INTERNET"),
    (2225409706, "data-science-Alura-2024"),
]


async def main():
    session_path = str(Path(__file__).resolve().parents[2] / "sessions" / "bit42_scan")
    out = []
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for canal_id, nome in CANAIS:
            out.append(f"\n{'='*70}\n{nome} ({canal_id})\n{'='*70}")
            try:
                count = 0
                async for msg in client.iter_messages(canal_id, limit=25):
                    texto = (msg.text or "").strip().replace("\n", " ")
                    if texto:
                        out.append(f"- {texto[:120]}")
                        count += 1
                    if count >= 15:
                        break
                if count == 0:
                    out.append("(sem mensagens de texto nas ultimas 25 - so midia)")
            except Exception as e:
                out.append(f"ERRO: {e}")

    Path("ementa_scan_dados.txt").write_text("\n".join(out), encoding="utf-8")
    print("salvo em ementa_scan_dados.txt")


if __name__ == "__main__":
    asyncio.run(main())
