"""
Compara pares de canais duplicados para decidir qual apagar com seguranca.

Para cada canal: total de mensagens, total de videos, soma dos tamanhos,
periodo coberto. O menor do par e candidato a exclusao — mas so depois de
conferir que nao tem material que o maior nao tem.

Uso:
    python 10_comparar_duplicatas.py

Resultado em: comparacao_duplicatas.txt
"""

import os, sys, asyncio
sys.stdout.reconfigure(encoding="utf-8")
from dotenv import load_dotenv
from telethon import TelegramClient
from telethon.tl.types import InputMessagesFilterVideo, MessageMediaDocument

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

SAIDA = "comparacao_duplicatas.txt"

# (rotulo, [(id, nome), (id, nome)])
PARES = [
    ("Cientista do Marketing Digital - V4 Company", [
        (2072857204, "Cientista do Marketing Digital-V4 Company"),
        (1789570336, "Cientista do Marketing Digital-V4 Company"),
    ]),
    ("100 Passos para Vender no Instagram 3", [
        (3628854059, "100 passos para vender no Instagram 3"),
        (3402611857, "##A00 100 passos para vender no Instagram 3"),
    ]),
    ("HardCopy PRO", [
        (3700286183, "#10 HardCopy PRO"),
        (3062051404, "#A00 HardCopy PRO"),
    ]),
    ("Light Copy + Stories 10x - Leandro Ladeira", [
        (1910304584, "Light Copy + Stories 10x 2023"),
        (1872008884, "Light Copy Stories 10x-2023"),
    ]),
    ("Outbox Club - Luiggi Stecca", [
        (3253384863, "##1 Outbox Club (ATUALIZADO)"),
        (2341501781, "#n4 Outbox Club"),
    ]),
    ("Darktube IA - Mayke", [
        (2571346120, "Darktube IA - Mayke"),
        (2489620936, "#n5 Darktube IA - Mayke"),
    ]),
    ("TikTok Dinheiro no Bolso - Lucas Bitencourt", [
        (3602908972, "Tiktok Dinheiro no Bolso (2)"),
        (2559750350, "Tiktok Dinheiro no Bolso (1)"),
    ]),
    ("Vivendo de Commissions - Rafael Pires", [
        (2633220237, "Vivendo de Commissions"),
        (2292557799, "#A2 Vivendo de Commissions-2023"),
    ]),
    ("Alem da Prospeccao 2.0 - Caroline Almeida", [
        (2470322976, "Treinamento Alem da Prospeccao 2 0 (a)"),
        (1898587536, "Treinamento Alem da Prospeccao 2 0 (b)"),
    ]),
    ("Anunciando Imoveis - David Rocha", [
        (3325545892, "##1 Anunciando Imoveis"),
        (1618015638, "Anunciando Imoveis-2020"),
    ]),
    ("Mentoria Viral Milionario - Kobata", [
        (2670606086, "#A01 MVM"),
        (2645909598, "#A03 MVM"),
    ]),
    ("Mentoria Mecanismo Dolar - Daiane", [
        (2391492040, "#n3 Mecanismo Dolar"),
        (2400717286, "#A2 Mecanismo Dolar"),
    ]),
    ("Formacao Gestor DR", [
        (3821838902, "#10 Formacao Gestor DR 2"),
        (3971409756, "Formacao Gestor Dr 2.0"),
    ]),
    ("Gestao de Trafego Organico", [
        (3020980565, "Gestao de trafego organico"),
        (2429874200, "#n2 GTO - Pedro"),
    ]),
    ("Maquina Automatica de Vendas - Icaro de Carvalho", [
        (3065594047, "Maquina Automatica de Vendas"),
        (2519255200, "#A2 MAV (O Novo Mercado) 2025"),
    ]),
    ("Deschamps", [
        (3389294135, "Deschamps (a)"),
        (3319761224, "Deschamps (b)"),
    ]),
]


async def perfil(client, cid):
    """Coleta metricas de um canal. Retorna dict ou erro."""
    try:
        ent = await client.get_entity(cid)
    except Exception as e:
        return {"erro": f"{type(e).__name__}: {e}"}

    d = {"titulo": getattr(ent, "title", "?"), "erro": None}

    # total de mensagens (rapido — server-side)
    try:
        tot = await client.get_messages(ent, limit=0)
        d["msgs"] = tot.total
    except Exception:
        d["msgs"] = None

    # total de videos (rapido — filtro server-side)
    try:
        vid = await client.get_messages(ent, limit=0, filter=InputMessagesFilterVideo)
        d["videos"] = vid.total
    except Exception:
        d["videos"] = None

    # soma de tamanho + periodo (itera so os videos)
    tam = 0
    n = 0
    primeira = ultima = None
    try:
        async for m in client.iter_messages(ent, filter=InputMessagesFilterVideo):
            n += 1
            if isinstance(m.media, MessageMediaDocument):
                tam += getattr(m.media.document, "size", 0) or 0
            if m.date:
                if ultima is None:
                    ultima = m.date
                primeira = m.date
    except Exception as e:
        d["aviso"] = f"iteracao parcial: {type(e).__name__}"

    d["videos_iter"] = n
    d["gb"] = tam / 1024**3
    d["de"] = primeira.strftime("%Y-%m-%d") if primeira else "?"
    d["ate"] = ultima.strftime("%Y-%m-%d") if ultima else "?"
    return d


async def main():
    linhas = []
    def out(s=""):
        print(s)
        linhas.append(s)

    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        out("COMPARACAO DE CANAIS DUPLICADOS")
        out("=" * 78)

        for rotulo, pares in PARES:
            out(f"\n\n{rotulo}")
            out("-" * 78)
            perfis = []
            for cid, apelido in pares:
                p = await perfil(client, cid)
                perfis.append((cid, apelido, p))
                if p["erro"]:
                    out(f"  {cid:>12}  {apelido[:38]:<38}  ERRO: {p['erro'][:28]}")
                else:
                    out(f"  {cid:>12}  {p['titulo'][:38]:<38}")
                    out(f"  {'':>12}  msgs={p['msgs']}  videos={p['videos']}  "
                        f"{p['gb']:.2f}GB  {p['de']} -> {p['ate']}")

            # veredito
            ok = [(c, a, p) for c, a, p in perfis if not p["erro"] and p["videos"] is not None]
            if len(ok) == 2:
                (c1, a1, p1), (c2, a2, p2) = ok
                if p1["videos"] == p2["videos"]:
                    out(f"  >> IDENTICOS em nº de video ({p1['videos']}). "
                        f"Apagar qualquer um — sugerido o mais antigo.")
                else:
                    maior = c1 if p1["videos"] > p2["videos"] else c2
                    menor = c2 if maior == c1 else c1
                    pm = p1 if maior == c1 else p2
                    pn = p2 if maior == c1 else p1
                    delta = pm["videos"] - pn["videos"]
                    out(f"  >> MANTER {maior} ({pm['videos']} videos) | "
                        f"CANDIDATO A APAGAR {menor} ({pn['videos']} videos, -{delta})")
            else:
                out("  >> INCONCLUSIVO — verificar manualmente.")

    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))
    print(f"\n\nSalvo em {SAIDA}")


if __name__ == "__main__":
    asyncio.run(main())
