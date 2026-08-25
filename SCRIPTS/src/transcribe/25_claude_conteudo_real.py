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

GREETING_MARKERS = [
    "seja muito bem-vindo", "seja bem-vindo", "welcome to the course", "welcome to a complet",
    "muito bem-vindo", "sejam muito bem-vindos", "fala galera, sejam", "seja muito bem vindo",
    "seja muito bem vinda", "welcome to",
]

def parece_saudacao(texto: str) -> bool:
    t = texto.lower()[:400]
    return any(m in t for m in GREETING_MARKERS) and len(texto) < 900

async def videos_ordenados(client, canal_id, limite=3000):
    msgs = []
    async for msg in client.iter_messages(canal_id, limit=limite):
        if msg.media and isinstance(msg.media, MessageMediaDocument):
            mime = getattr(msg.media.document, "mime_type", "") or ""
            if mime.startswith("video/"):
                msgs.append(msg)
    msgs.sort(key=lambda m: m.date)
    return msgs

async def baixar_transcrever(client, msg, pasta_temp, model):
    titulo = (msg.text or f"video_{msg.id}")[:80].strip()
    titulo = re.sub(r'[\\/*?:"<>|]', "", titulo) or f"video_{msg.id}"
    ext = mimetypes.guess_extension(getattr(msg.media.document, "mime_type", "") or "") or ".mp4"
    caminho = pasta_temp / f"{msg.id}{ext}"
    await client.download_media(msg, file=str(caminho))
    segments, info = model.transcribe(str(caminho), beam_size=5)
    texto = " ".join(seg.text.strip() for seg in segments)
    caminho.unlink(missing_ok=True)
    return titulo, texto

async def primeiro_video_com_conteudo(client, canal_id, pasta_temp, model, max_tentativas=5):
    msgs = await videos_ordenados(client, canal_id)
    for i, msg in enumerate(msgs[:max_tentativas]):
        print(f"    tentando video indice {i}...")
        titulo, texto = await baixar_transcrever(client, msg, pasta_temp, model)
        if parece_saudacao(texto):
            print(f"    -> saudacao, pulando: {titulo[:50]}")
            continue
        return i, titulo, texto
    return None, None, None

CANAIS = [
    (4302612007, "Claudepro - Rafavoss"),
    (3911198720, "Mestre do Claude - Vinicius Guimaraes"),
    (3989579462, "Claude Academy - Avora AI"),
    (4375620164, "Claude Impressionador"),
    (3489711278, "Elite da IA - Claude - Nathan Lopes"),
    (3931282956, "ClaudePRO - RafaVoss (2)"),
    (3555938361, "The Claude Master Class - From First Prompt to Power User"),
]


async def main():
    model = WhisperModel('base', device='cpu', compute_type='int8')
    async with TelegramClient(str((Path(__file__).resolve().parents[2] / 'sessions' / 'bit42_grupo')), g22.API_ID, g22.API_HASH) as client:
        for canal_id, nome_curso in CANAIS:
            print(f"\n{'='*70}\n{nome_curso}\n{'='*70}")
            pasta_saida = g22.SAIDA_BASE / (g22.slug(nome_curso) + '_' + str(canal_id))
            pasta_saida.mkdir(parents=True, exist_ok=True)
            pasta_temp = Path(tempfile.mkdtemp(prefix="claude_real_"))
            try:
                idx, titulo, texto = await primeiro_video_com_conteudo(client, canal_id, pasta_temp, model)
                if idx is None:
                    print("  nenhum video com conteudo real nos primeiros tentados.")
                    continue
                arquivo_md = pasta_saida / f"modulo_real_idx{idx:02d}.md"
                conteudo = (
                    f"# {titulo} — Primeiro video com conteudo real (indice {idx})\n\n"
                    f"**Canal:** {nome_curso}\n**Canal ID:** {canal_id}\n**Titulo:** {titulo}\n"
                    f"**Transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n\n" + texto + "\n"
                )
                arquivo_md.write_text(conteudo, encoding="utf-8")
                print(f"  salvo: {arquivo_md}")
            except Exception as e:
                print(f"  ERRO: {e}")
            finally:
                shutil.rmtree(pasta_temp, ignore_errors=True)
    print("\nConcluido grupo claude.")


if __name__ == "__main__":
    asyncio.run(main())
