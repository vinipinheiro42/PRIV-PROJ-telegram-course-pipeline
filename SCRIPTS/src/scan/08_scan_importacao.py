"""
Escaneia os 3 canais de importação e extrai TODO o conteúdo de texto
para análise de fornecedores, plataformas e fontes de importação.
"""

import os, asyncio, re, sys
sys.stdout.reconfigure(encoding="utf-8")
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import MessageMediaWebPage

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

CANAIS = [
    {"id": 1534822497, "nome": "Importação da China - China Link Trading"},
    {"id": 1656586825, "nome": "Sheik Da Importação - Andre Victor"},
    {"id": 2104553712, "nome": "Academia do Importador (ATUALIZADO)"},
]

KEYWORDS = [
    # Plataformas de sourcing
    "alibaba", "aliexpress", "1688", "taobao", "dhgate", "made-in-china",
    "shopee", "amazon", "shein", "temu",
    # Tipos de fornecedor
    "fornecedor", "fabricante", "atacadista", "distribuidor", "importador",
    "supplier", "factory", "manufatura", "fábrica",
    # Localidades
    "china", "yiwu", "guangzhou", "shenzhen", "hong kong", "brasil",
    "eua", "estados unidos", "paraguai", "miami",
    # Logística/internac
    "frete", "carga", "importar", "importação", "despacho", "alfândega",
    "siscomex", "ncm", "duty", "imposto", "radar",
    # Agentes
    "agente", "trading", "intermediário", "representante",
]

async def scan_canal(client, canal_id, canal_nome, limite=500):
    print(f"\n{'═'*65}")
    print(f"📡  {canal_nome}  (id={canal_id})")
    print(f"{'═'*65}")

    mensagens_relevantes = []
    total = 0

    try:
        async for msg in client.iter_messages(canal_id, limit=limite):
            texto = (msg.text or "").strip()
            if not texto or len(texto) < 40:
                continue

            total += 1
            texto_lower = texto.lower()
            hits = [kw for kw in KEYWORDS if kw in texto_lower]

            if hits:
                mensagens_relevantes.append({
                    "id": msg.id,
                    "data": msg.date.strftime("%Y-%m-%d"),
                    "hits": hits,
                    "texto": texto,
                })

    except Exception as e:
        print(f"  ❌ Erro: {e}")
        return []

    print(f"  Mensagens texto lidas : {total}")
    print(f"  Com keywords relevantes: {len(mensagens_relevantes)}")
    return mensagens_relevantes


async def main():
    output_path = "scan_importacao_resultado.txt"

    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("SCAN DE IMPORTAÇÃO — FONTES E FORNECEDORES\n")
            f.write("=" * 65 + "\n\n")

            for canal in CANAIS:
                resultados = await scan_canal(client, canal["id"], canal["nome"])

                f.write(f"\n{'='*65}\n")
                f.write(f"CANAL: {canal['nome']}\n")
                f.write(f"{'='*65}\n\n")

                for item in resultados:
                    f.write(f"[{item['data']}] msg_id={item['id']}\n")
                    f.write(f"Keywords: {', '.join(item['hits'])}\n")
                    f.write(f"{item['texto']}\n")
                    f.write("-" * 50 + "\n\n")

                if not resultados:
                    f.write("(nenhuma mensagem relevante encontrada)\n\n")

    print(f"\n✅ Resultado salvo em: {output_path}")


asyncio.run(main())
