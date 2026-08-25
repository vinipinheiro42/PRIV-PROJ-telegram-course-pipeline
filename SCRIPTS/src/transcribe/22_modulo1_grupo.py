"""
Transcreve o modulo 1 (primeiro video) de TODOS os canais de um grupo de
conteudo (mesmo assunto), para unificacao manual posterior.

Salva cada um em: PESSOAL/TRANSCRICAO/<NOME_CURSO>/modulo_01.md

Uso: editar CANAIS abaixo e rodar.
"""
import os
import re
import asyncio
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

SAIDA_BASE = Path(r"C:\Users\luiz.pinheiro\Desktop\VINI\PESSOAL\TRANSCRICAO")
MODELO_WHISPER = "base"

CANAIS = [
    (4302612007, "Claudepro - Rafavoss"),
    (3911198720, "Mestre do Claude - Vinicius Guimaraes"),
    (3989579462, "Claude Academy - Avora AI"),
    (4375620164, "Claude Impressionador"),
    (3489711278, "Elite da IA - Claude - Nathan Lopes"),
    (3931282956, "ClaudePRO - RafaVoss"),
    (3555938361, "The Claude Master Class - From First Prompt to Power User"),
]


def slug(nome: str) -> str:
    s = re.sub(r"[^\w\s-]", "", nome, flags=re.UNICODE).strip()
    s = re.sub(r"[\s-]+", "_", s)
    return s[:80]


async def primeiro_video(client, canal_id: int, pasta_temp: Path):
    from telethon.tl.types import MessageMediaDocument
    import mimetypes

    msgs = []
    async for msg in client.iter_messages(canal_id, limit=3000):
        if msg.media and isinstance(msg.media, MessageMediaDocument):
            doc = msg.media.document
            mime = getattr(doc, "mime_type", "") or ""
            if mime.startswith("video/"):
                msgs.append(msg)
    if not msgs:
        return None
    msgs.sort(key=lambda m: m.date)
    primeiro = msgs[0]
    titulo = (primeiro.text or f"video_{primeiro.id}")[:80].strip()
    titulo = re.sub(r'[\\/*?:"<>|]', "", titulo) or f"video_{primeiro.id}"
    ext = mimetypes.guess_extension(getattr(primeiro.media.document, "mime_type", "") or "") or ".mp4"
    caminho = pasta_temp / f"{primeiro.id}{ext}"
    print(f"  baixando modulo 1: {titulo[:60]}")
    await client.download_media(primeiro, file=str(caminho))
    return caminho, titulo


async def main():
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    print(f"Carregando modelo Whisper '{MODELO_WHISPER}'...")
    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")

    session_path = str(Path(__file__).resolve().parents[2] / "sessions" / "bit42_grupo")
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for canal_id, nome_curso in CANAIS:
            print(f"\n{'='*70}\n{nome_curso}\n{'='*70}")
            pasta_saida = SAIDA_BASE / slug(nome_curso)
            pasta_saida.mkdir(parents=True, exist_ok=True)
            arquivo_md = pasta_saida / "modulo_01.md"
            if arquivo_md.exists():
                print("  ja existe, pulando.")
                continue

            pasta_temp = Path(tempfile.mkdtemp(prefix="mod1grp_"))
            try:
                resultado = await primeiro_video(client, canal_id, pasta_temp)
                if not resultado:
                    print("  nenhum video encontrado.")
                    continue
                caminho, titulo = resultado
                segments, info = model.transcribe(str(caminho), beam_size=5)
                texto = " ".join(seg.text.strip() for seg in segments)
                conteudo = (
                    f"# {nome_curso} — Modulo 01\n\n"
                    f"**Canal ID:** {canal_id}\n"
                    f"**Titulo do video:** {titulo}\n"
                    f"**Transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
                    "---\n\n" + texto + "\n"
                )
                arquivo_md.write_text(conteudo, encoding="utf-8")
                print(f"  salvo: {arquivo_md}")
                caminho.unlink(missing_ok=True)
            except Exception as e:
                print(f"  ERRO: {e}")
            finally:
                shutil.rmtree(pasta_temp, ignore_errors=True)

    print("\nConcluido modulo 1 do grupo.")


if __name__ == "__main__":
    asyncio.run(main())
