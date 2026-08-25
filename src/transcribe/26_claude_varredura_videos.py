"""
Transcreve os primeiros N videos de cada canal Claude (sem filtro, salva todos
como candidatos numerados), para eu (Claude/analise) julgar qual e o primeiro
com ensino real, em vez de depender so de heuristica de keyword.
"""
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
    (4302612007, "Claudepro - Rafavoss", 2),       # ja tem idx0,1 -> pega a partir do idx2
    (3911198720, "Mestre do Claude - Vinicius Guimaraes", 1),
    (3989579462, "Claude Academy - Avora AI", 1),
    (4375620164, "Claude Impressionador", 1),
    (3489711278, "Elite da IA - Claude - Nathan Lopes", 1),
    (3555938361, "The Claude Master Class - From First Prompt to Power User", 1),
]
QTD_POR_CANAL = 3  # quantos videos extras buscar a partir do indice inicial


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


async def main():
    model = WhisperModel('base', device='cpu', compute_type='int8')
    async with TelegramClient(str(Path('bit42_grupo')), g22.API_ID, g22.API_HASH) as client:
        for canal_id, nome_curso, idx_inicio in CANAIS:
            print(f"\n{'='*70}\n{nome_curso} (a partir do indice {idx_inicio})\n{'='*70}")
            pasta_saida = g22.SAIDA_BASE / (g22.slug(nome_curso) + '_' + str(canal_id))
            pasta_saida.mkdir(parents=True, exist_ok=True)
            msgs = await videos_ordenados(client, canal_id)
            pasta_temp = Path(tempfile.mkdtemp(prefix="varred_"))
            try:
                for i in range(idx_inicio, min(idx_inicio + QTD_POR_CANAL, len(msgs))):
                    msg = msgs[i]
                    arquivo_md = pasta_saida / f"candidato_idx{i:02d}.md"
                    if arquivo_md.exists():
                        continue
                    print(f"  baixando indice {i}...")
                    try:
                        titulo, texto = await baixar_transcrever(client, msg, pasta_temp, model)
                    except Exception as e:
                        print(f"    ERRO: {e}")
                        continue
                    conteudo = (
                        f"# Candidato idx{i:02d} — {nome_curso}\n\n"
                        f"**Canal ID:** {canal_id}\n**Titulo:** {titulo}\n"
                        f"**Transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n\n" + texto + "\n"
                    )
                    arquivo_md.write_text(conteudo, encoding="utf-8")
                    print(f"    salvo: {arquivo_md}")
            finally:
                shutil.rmtree(pasta_temp, ignore_errors=True)
    print("\nConcluido varredura.")


if __name__ == "__main__":
    asyncio.run(main())
