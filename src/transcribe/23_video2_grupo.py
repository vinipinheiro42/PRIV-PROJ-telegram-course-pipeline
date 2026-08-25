import asyncio, tempfile, shutil, re
from pathlib import Path
from datetime import datetime
import importlib.util
spec = importlib.util.spec_from_file_location('g22', Path(__file__).parent / '22_modulo1_grupo.py')
g22 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g22)
from telethon import TelegramClient
from telethon.tl.types import MessageMediaDocument
from faster_whisper import WhisperModel
import mimetypes

CANAIS = [
    (4302612007, "Claudepro - Rafavoss"),
    (3911198720, "Mestre do Claude - Vinicius Guimaraes"),
    (3989579462, "Claude Academy - Avora AI"),
    (4375620164, "Claude Impressionador"),
    (3489711278, "Elite da IA - Claude - Nathan Lopes"),
    (3931282956, "ClaudePRO - RafaVoss (2)"),
    (3555938361, "The Claude Master Class - From First Prompt to Power User"),
]

async def segundo_video(client, canal_id, pasta_temp):
    msgs = []
    async for msg in client.iter_messages(canal_id, limit=3000):
        if msg.media and isinstance(msg.media, MessageMediaDocument):
            mime = getattr(msg.media.document, "mime_type", "") or ""
            if mime.startswith("video/"):
                msgs.append(msg)
    if len(msgs) < 2:
        return None
    msgs.sort(key=lambda m: m.date)
    segundo = msgs[1]
    titulo = (segundo.text or f"video_{segundo.id}")[:80].strip()
    titulo = re.sub(r'[\/*?:"<>|]', "", titulo) or f"video_{segundo.id}"
    ext = mimetypes.guess_extension(getattr(segundo.media.document, "mime_type", "") or "") or ".mp4"
    caminho = pasta_temp / f"{segundo.id}{ext}"
    print(f"  baixando video 2: {titulo[:60]}")
    await client.download_media(segundo, file=str(caminho))
    return caminho, titulo

async def main():
    model = WhisperModel('base', device='cpu', compute_type='int8')
    async with TelegramClient(str((Path(__file__).resolve().parents[2] / 'sessions' / 'bit42_grupo')), g22.API_ID, g22.API_HASH) as client:
        for canal_id, nome_curso in CANAIS:
            print(f"\n{'='*70}\n{nome_curso}\n{'='*70}")
            pasta_saida = g22.SAIDA_BASE / (g22.slug(nome_curso) + '_' + str(canal_id))
            pasta_saida.mkdir(parents=True, exist_ok=True)
            arquivo_md = pasta_saida / "video_02.md"
            pasta_temp = Path(tempfile.mkdtemp(prefix="v2_"))
            try:
                resultado = await segundo_video(client, canal_id, pasta_temp)
                if not resultado:
                    print("  sem segundo video.")
                    continue
                caminho, titulo = resultado
                segments, info = model.transcribe(str(caminho), beam_size=5)
                texto = " ".join(seg.text.strip() for seg in segments)
                conteudo = (
                    f"# {nome_curso} — Video 02\n\n**Canal ID:** {canal_id}\n"
                    f"**Titulo:** {titulo}\n**Transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n\n" + texto + "\n"
                )
                arquivo_md.write_text(conteudo, encoding="utf-8")
                print(f"  salvo: {arquivo_md}")
                caminho.unlink(missing_ok=True)
            except Exception as e:
                print(f"  ERRO: {e}")
            finally:
                shutil.rmtree(pasta_temp, ignore_errors=True)
    print("\nConcluido video 2 do grupo.")

asyncio.run(main())
