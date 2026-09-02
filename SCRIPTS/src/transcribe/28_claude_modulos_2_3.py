"""
Transcreve videos especificos (por indice) dos 6 canais Claude para os
modulos 02 (Fundamentos/Config) e 03 (Skills), com base no mapeamento ja
validado na sessao de planejamento.

Salva em TRANSCRICOES/CLAUDE/CURSO_NN_<nome>/moduloXX_idxYY.md
"""
import os, re, asyncio, tempfile, shutil, mimetypes
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

BASE = Path(__file__).resolve().parents[2]  # SCRIPTS/
REPO = BASE.parent  # 05_TELEGRAM_PIPELINE/
SAIDA = REPO / "TRANSCRICOES" / "CLAUDE"
MODELO_WHISPER = "base"

# (canal_id, nome, pasta_curso, {modulo: [idx,...]})
CANAIS = [
    (3989579462, "Claude Academy - Avora AI", "CURSO_01_Claude_Academy",
        {"02": [2, 3], "03": [4]}),
    (4375620164, "Claude Impressionador", "CURSO_02_Claude_Impressionador",
        {"02": [4, 6], "03": [19]}),
    (3489711278, "Elite da IA - Claude - Nathan Lopes", "CURSO_03_Elite_da_IA_Claude",
        {"02": [2, 9, 10], "03": [15]}),
    (3911198720, "Mestre do Claude - Vinicius Guimaraes", "CURSO_04_Mestre_do_Claude",
        {"02": [4], "03": [6]}),
    (4302612007, "Claudepro - Rafavoss", "CURSO_05_Claudepro_Rafavoss",
        {"02": [9, 10], "03": [15, 16]}),
    (3555938361, "The Claude Master Class - From First Prompt to Power User", "CURSO_06_Claude_Master_Class",
        {"02": [3, 4, 5, 6, 7], "03": [35, 36]}),
]


def slug(nome: str) -> str:
    s = re.sub(r"[^\w\s-]", "", nome, flags=re.UNICODE).strip()
    s = re.sub(r"[\s-]+", "_", s)
    return s[:80]


async def videos_ordenados(client, canal_id, limite=3000):
    from telethon.tl.types import MessageMediaDocument
    msgs = []
    async for msg in client.iter_messages(canal_id, limit=limite):
        if msg.media and isinstance(msg.media, MessageMediaDocument):
            mime = getattr(msg.media.document, "mime_type", "") or ""
            if mime.startswith("video/"):
                msgs.append(msg)
    msgs.sort(key=lambda m: m.date)
    return msgs


async def baixar_transcrever(client, msg, pasta_temp, model):
    titulo = (msg.text or f"video_{msg.id}")[:100].strip().replace("\n", " ")
    ext = mimetypes.guess_extension(getattr(msg.media.document, "mime_type", "") or "") or ".mp4"
    caminho = pasta_temp / f"{msg.id}{ext}"
    await client.download_media(msg, file=str(caminho))
    segments, info = model.transcribe(str(caminho), beam_size=5)
    texto = " ".join(seg.text.strip() for seg in segments)
    caminho.unlink(missing_ok=True)
    return titulo, texto


async def main():
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")
    session_path = str(REPO / "SCRIPTS" / "sessions" / "bit42_scan")
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for canal_id, nome, pasta_curso, modulos in CANAIS:
            print(f"\n{'='*70}\n{nome}\n{'='*70}")
            pasta_saida = SAIDA / pasta_curso
            pasta_saida.mkdir(parents=True, exist_ok=True)
            msgs = await videos_ordenados(client, canal_id)
            print(f"  total videos disponiveis: {len(msgs)}")
            for modulo, idxs in modulos.items():
                for idx in idxs:
                    if idx >= len(msgs):
                        print(f"  [modulo{modulo}] idx{idx:02d} fora do range, pulando")
                        continue
                    destino = pasta_saida / f"modulo{modulo}_idx{idx:02d}.md"
                    if destino.exists() and len(destino.read_text(encoding="utf-8")) > 200:
                        print(f"  [modulo{modulo}] idx{idx:02d} ja transcrito, pulando")
                        continue
                    msg = msgs[idx]
                    pasta_temp = Path(tempfile.mkdtemp(prefix="claude_m23_"))
                    try:
                        print(f"  [modulo{modulo}] baixando/transcrevendo idx{idx:02d}...")
                        titulo, texto = await baixar_transcrever(client, msg, pasta_temp, model)
                        conteudo = (
                            f"# {titulo} (indice {idx})\n\n"
                            f"**Canal:** {nome}\n**Canal ID:** {canal_id}\n"
                            f"**Modulo:** {modulo}\n"
                            f"**Transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n\n"
                            + texto + "\n"
                        )
                        destino.write_text(conteudo, encoding="utf-8")
                        print(f"    salvo: {destino}")
                    except Exception as e:
                        print(f"    ERRO idx{idx:02d}: {e}")
                    finally:
                        shutil.rmtree(pasta_temp, ignore_errors=True)
    print("\nConcluido modulos 2 e 3 Claude.")


if __name__ == "__main__":
    asyncio.run(main())
