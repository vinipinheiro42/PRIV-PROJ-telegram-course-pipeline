"""
Passo 1: conecta ao Telegram e lista todos os canais/grupos que você segue.
Na primeira execução vai pedir: número de telefone + código de verificação.
Depois disso cria bit42.session e não pede mais.
"""

import os
import sys
import asyncio
sys.stdout.reconfigure(encoding="utf-8")
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import Channel, Chat

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"

API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

async def listar_canais():
    async with TelegramClient(str(SESSIONS_DIR / "bit42_mod1"), API_ID, API_HASH) as client:
        print("Conectado!\n")
        print(f"{'ID':<15} {'Tipo':<10} {'Nome'}")
        print("-" * 70)

        canais = []
        async for dialog in client.iter_dialogs():
            entity = dialog.entity

            if isinstance(entity, Channel):
                tipo = "canal" if entity.broadcast else "grupo"
            elif isinstance(entity, Chat):
                tipo = "grupo"
            else:
                continue  # ignora conversas privadas

            canais.append({
                "id":   entity.id,
                "tipo": tipo,
                "nome": dialog.name,
            })
            print(f"{entity.id:<15} {tipo:<10} {dialog.name}")

        print(f"\nTotal: {len(canais)} canais/grupos")

        # Salva lista em arquivo para uso posterior
        with open("canais.txt", "w", encoding="utf-8") as f:
            f.write(f"{'ID':<15} {'Tipo':<10} {'Nome'}\n")
            f.write("-" * 70 + "\n")
            for c in canais:
                f.write(f"{c['id']:<15} {c['tipo']:<10} {c['nome']}\n")
            f.write(f"\nTotal: {len(canais)}\n")

        print("\nLista salva em canais.txt")

asyncio.run(listar_canais())
