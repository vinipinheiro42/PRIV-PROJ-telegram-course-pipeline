"""
Remove todos os canais de uma categoria da taxonomia.

Uso:
    python 13_apagar_categoria.py 20                    # dry-run
    python 13_apagar_categoria.py 20 --apply            # executa
    python 13_apagar_categoria.py 20 --apply --min-conf 0.5   # so alta/media

--min-conf protege classificacoes incertas: canais que entraram na categoria
por palpite (confianca baixa) ficam de fora por padrao, porque sair de canal
privado no Telegram costuma ser irreversivel.
"""
import os, sys, json, asyncio
sys.stdout.reconfigure(encoding="utf-8")
from dotenv import load_dotenv
from telethon import TelegramClient

load_dotenv()
from pathlib import Path
SCRIPTS_DIR = Path(__file__).resolve().parents[2]
SESSIONS_DIR = SCRIPTS_DIR / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

if len(sys.argv) < 2 or not sys.argv[1].isdigit():
    print(__doc__)
    sys.exit(1)

CAT      = sys.argv[1].zfill(2)
APPLY    = "--apply" in sys.argv
MIN_CONF = 0.5
if "--min-conf" in sys.argv:
    MIN_CONF = float(sys.argv[sys.argv.index("--min-conf") + 1])

# nunca remover, independente de classificacao
PROTEGIDOS = {2855685984}

regs = json.load(open(SCRIPTS_DIR / "data" / "canais_classificados.json", encoding="utf-8"))
alvos = [r for r in regs
         if r["categoria_primaria"] == CAT and r["canal_id"] not in PROTEGIDOS]

if not alvos:
    print(f"Nenhum canal na categoria {CAT}.")
    sys.exit(0)

apagar = [r for r in alvos if r["confianca"] >= MIN_CONF]
segura = [r for r in alvos if r["confianca"] <  MIN_CONF]


async def main():
    modo = "APPLY — apagando" if APPLY else "DRY-RUN — nada sera apagado"
    print(f"Categoria {CAT} | {len(alvos)} canais | {modo}")
    print("=" * 74)

    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        dialogos = {}
        async for d in client.iter_dialogs():
            if hasattr(d.entity, "id"):
                dialogos[d.entity.id] = d

        print(f"\nA REMOVER ({len(apagar)}) — confianca >= {MIN_CONF}")
        print("-" * 74)
        feitos = ausentes = falhas = 0
        for r in apagar:
            cid, nome = r["canal_id"], r["nome"]
            if cid not in dialogos:
                print(f"  ja fora    {cid:>12}  {nome[:46]}")
                ausentes += 1
                continue
            if APPLY:
                try:
                    await client.delete_dialog(dialogos[cid].entity)
                    print(f"  APAGADO    {cid:>12}  {nome[:46]}")
                    feitos += 1
                except Exception as e:
                    print(f"  FALHOU     {cid:>12}  {nome[:34]}  {type(e).__name__}")
                    falhas += 1
            else:
                print(f"  apagaria   {cid:>12}  {nome[:46]}")

        if segura:
            print(f"\nRETIDOS ({len(segura)}) — confianca < {MIN_CONF}, classificacao incerta")
            print("-" * 74)
            for r in segura:
                print(f"  retido     {r['canal_id']:>12}  {r['nome'][:46]}")
            print(f"\n  Para incluir: --min-conf 0")

        if APPLY:
            print(f"\n{'=' * 74}")
            print(f"apagados={feitos}  ja_fora={ausentes}  falhas={falhas}")
        else:
            print(f"\n{'=' * 74}")
            print(f"Para executar:  python 13_apagar_categoria.py {CAT} --apply")


asyncio.run(main())
