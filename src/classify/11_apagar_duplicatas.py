"""
Remove canais duplicados / inacessiveis pela API.

Resolve por ID (nao por nome), entao nao ha risco de apagar o par errado
quando dois canais tem titulo identico.

Uso:
    python 11_apagar_duplicatas.py           # dry-run: so mostra o que faria
    python 11_apagar_duplicatas.py --apply   # executa de fato

Percorre os dialogos em vez de get_entity() — assim tambem alcanca canais
restritos, que nao respondem a resolucao direta.
"""

import os, sys, asyncio
sys.stdout.reconfigure(encoding="utf-8")
from dotenv import load_dotenv
from telethon import TelegramClient

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

APPLY = "--apply" in sys.argv

# ─── ALVOS ────────────────────────────────────────────────────────────────────

DUPLICATAS = {
    3402611857: "##A00 100 passos para vender no Instagram 3  (identico ao sem prefixo)",
    3821838902: "#10 Formacao Gestor DR 2                     (identico ao 2.0)",
    3020980565: "Gestao de trafego organico                   (canal vazio, 0 videos)",
    2633220237: "Vivendo de Commissions - Rafael Pires        (26 vid, contido no de 84)",
    2391492040: "#n3 Mentoria Mecanismo Dolar - Daiane        (88 vid, contido no de 132)",
    1618015638: "Anunciando Imoveis-David Rocha-2020          (45 vid, contido no de 49)",
}

INACESSIVEIS = {
    3700286183: "#10 HardCopy PRO",
    1910304584: "Light Copy + Stories 10x 2023 - Leandro Ladeira",
    2341501781: "#n4 Outbox Club - Luiggi Stecca",
    2571346120: "Darktube IA - Mayke",
    2489620936: "#n5 Darktube IA - Mayke",
    2559750350: "Tiktok Dinheiro no Bolso - Lucas Bitencourt",
    2470322976: "Treinamento Alem da Prospeccao 2 0 - Caroline Almeida",
    2072857204: "Cientista do Marketing Digital - V4 Company (copia morta)",
    3319761224: "Deschamps (copia morta)",
}

# Nunca tocar — pares que parecem duplicata mas nao sao.
PROTEGIDOS = {
    2670606086: "#A01 Mentoria Viral Milionario (MVM) - Kobata",
    2645909598: "#A03 MVM - Mentoria Viral Milionario - KOBATA",
    3065594047: "Maquina Automatica de Vendas - Icaro de Carvalho",
    2519255200: "#A2 (MAV) - MAQUINA AUTOMATICA DE VENDAS 2025",
    2855685984: "Bit42 - Empreendendo com Dados (proprio)",
}

ALVOS = {**DUPLICATAS, **INACESSIVEIS}

assert not (set(ALVOS) & set(PROTEGIDOS)), "alvo colide com protegido"


async def main():
    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        print(f"{'DRY-RUN — nada sera apagado' if not APPLY else 'MODO APPLY — apagando'}")
        print("=" * 74)

        # mapeia dialogos existentes por id
        dialogos = {}
        async for d in client.iter_dialogs():
            ent = d.entity
            if hasattr(ent, "id"):
                dialogos[ent.id] = d

        achados, ausentes = [], []
        for cid, rotulo in ALVOS.items():
            if cid in dialogos:
                achados.append((cid, rotulo, dialogos[cid]))
            else:
                ausentes.append((cid, rotulo))

        print(f"\nAinda inscrito em {len(achados)} de {len(ALVOS)} alvos.\n")

        if ausentes:
            print("-" * 74)
            print(f"JA REMOVIDOS ({len(ausentes)}) — nada a fazer")
            print("-" * 74)
            for cid, rotulo in ausentes:
                print(f"  ok   {cid:>12}  {rotulo}")

        if achados:
            print("\n" + "-" * 74)
            print(f"PENDENTES ({len(achados)})")
            print("-" * 74)
            for cid, rotulo, d in achados:
                titulo = getattr(d.entity, "title", "?")
                if APPLY:
                    try:
                        await client.delete_dialog(d.entity)
                        print(f"  APAGADO  {cid:>12}  {titulo[:44]}")
                    except Exception as e:
                        print(f"  FALHOU   {cid:>12}  {titulo[:30]}  {type(e).__name__}")
                else:
                    print(f"  apagaria {cid:>12}  {titulo[:44]}")
                    print(f"  {'':>21}  {rotulo}")

        # confere que os protegidos continuam intactos
        print("\n" + "-" * 74)
        print("PROTEGIDOS — devem permanecer")
        print("-" * 74)
        for cid, rotulo in PROTEGIDOS.items():
            estado = "presente" if cid in dialogos else "AUSENTE (ja removido antes?)"
            print(f"  {estado:<28} {cid:>12}  {rotulo[:40]}")

        if not APPLY and achados:
            print("\n" + "=" * 74)
            print("Para executar:  python 11_apagar_duplicatas.py --apply")


if __name__ == "__main__":
    asyncio.run(main())
