"""
ETAPA DE MATERIA-PRIMA (nao produz notebook nem faz comparacao entre cursos). Baixa e
transcreve, curso por curso, os cursos priorizados da area ANALISE_DADOS: primeiro o Top 10
original (apos o split 2026-08-26, curso #6 em diante), depois a expansao 2026-08-27/28 com
todos os outros canais mapeados na subarea:
- Formacao Analista de Dados-Asimov (canal 3810612695) — Top 10 #6
- Python para Analise de Dados - Comunidade Bruce Fonseca (canal 3865689992) — Top 10 #7
- Preditiva Analytics - Escola de Analise de Dados (canal 3848979781) — Top 10 #8
- Alura - Python, Data Science no OCI e Oracle Analytics (canal 2047610736) — Top 10 #9
- Excel generico, indexado por DevWorldHub (canal 2013082098) — expansao
- Curso Completo de Excel (canal 1914583658) — expansao
- O Curso Completo Microsoft Excel - Joao Paulo de Lira (canal 1399686813) — expansao
- Imersao Excel - Karine Lagos (canal 1936863161) — expansao
- #n5 Preditiva (canal 2431442512) — expansao, usa indices_fixos (ver comentario no CURSOS)

Resume automatico: pula qualquer indice cujo arquivo de destino ja existe (permite matar e
relancar sem perder progresso).
Salva em TRANSCRICOES/ANALISE_DADOS/CURSO_NN_.../modulo_real_idxNN.md

PROXIMO PASSO (manual, fora deste script): depois que os cursos desejados estiverem
transcritos, ler o conteudo de TODOS eles, deduplicar/fundir explicacoes repetidas e escrever
TRANSCRICOES/ANALISE_DADOS/UNIFICADO/SINTESE_<nome>.md — so entao rodar
FORMACOES/rebuild_area_notebook.py para gerar o .ipynb unico da area. Ver
docs/WORKFLOW_UNIFICACAO.md.
"""
import os, asyncio, tempfile, shutil, mimetypes
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
API_ID = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

REPO = Path(__file__).resolve().parents[2].parent
MODELO_WHISPER = "base"

CURSOS = [
    {
        "canal_id": 3810612695,
        "nome": "Formacao Analista de Dados - Asimov",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_06_Formacao_Analista_Dados_Asimov",
        "max_reais": 10,
    },
    {
        "canal_id": 3865689992,
        "nome": "Python para Analise de Dados - Comunidade Bruce Fonseca",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_07_Python_Analise_Dados_Bruce_Fonseca",
        "max_reais": 10,
    },
    {
        "canal_id": 3848979781,
        "nome": "Preditiva Analytics - Escola de Analise de Dados",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_08_Preditiva_Analytics",
        "max_reais": 10,
    },
    {
        "canal_id": 2047610736,
        "nome": "Alura - Python, Data Science no OCI e Oracle Analytics",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_09_Alura_Python_Data_Science_OCI",
        "max_reais": 10,
    },
    {
        "canal_id": 2013082098,
        "nome": "Excel (generico, indexado por DevWorldHub)",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_10_Excel_Generico",
        "max_reais": 10,
        # Primeira rodada (idx00-11) capturou so conteudo administrativo (instrucoes de
        # plataforma, grupo de alunos no Facebook) - nao passou no filtro de saudacao por
        # serem videos longos/substantivos, mas sem nada tecnico. Os 10 arquivos errados
        # foram apagados. Titulos reescaneados em 2026-08-28 confirmam que o conteudo
        # tecnico real comeca em idx012 ("Conceitos Introdutorios - Nomenclaturas").
        "indices_fixos": list(range(12, 22)),
    },
    {
        "canal_id": 1914583658,
        "nome": "Curso Completo de Excel",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_11_Curso_Completo_Excel",
        "max_reais": 10,
    },
    {
        "canal_id": 1399686813,
        "nome": "O Curso Completo Microsoft Excel - Joao Paulo de Lira",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_12_Excel_Joao_Paulo_Lira",
        "max_reais": 10,
    },
    {
        "canal_id": 1936863161,
        "nome": "Imersao Excel - Karine Lagos",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_13_Imersao_Excel_Karine_Lagos",
        "max_reais": 10,
    },
    {
        "canal_id": 2431442512,
        "nome": "#n5 Preditiva",
        "pasta": REPO / "TRANSCRICOES" / "ANALISE_DADOS" / "CURSO_14_n5_Preditiva",
        "max_reais": 10,
        # Canal com 304 videos misturando aula real (Excel/Fundamentos de Analytics) com
        # mentoria em grupo gravada (Mentoria_YYYYMMDD, 40-70min, nao e aula estruturada) e
        # video de boas-vindas/comunidade. Amostragem em 2026-08-27 confirmou que idx000-019
        # sao boas-vindas/backup de trilha/certificados/mentoria/comunidade (pular) e a partir
        # de idx020 comeca uma sequencia limpa de aulas de Excel para analise de dados
        # (Fundamentos de Analytics). Por isso usamos indices fixos em vez do scan cronologico
        # padrao dos [:40] primeiros videos.
        "indices_fixos": list(range(20, 30)),
    },
]

GREETING_MARKERS = [
    "seja muito bem-vindo", "seja bem-vindo", "welcome to the course", "welcome to a complet",
    "muito bem-vindo", "sejam muito bem-vindos", "fala galera, sejam", "seja muito bem vindo",
    "seja muito bem vinda", "welcome to",
]


def parece_saudacao(texto: str) -> bool:
    t = texto.lower()[:400]
    return any(m in t for m in GREETING_MARKERS) and len(texto) < 900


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


async def processar_curso(client, model, curso):
    canal_id = curso["canal_id"]
    nome = curso["nome"]
    saida = curso["pasta"]
    max_reais = curso["max_reais"]
    saida.mkdir(parents=True, exist_ok=True)

    print(f"\n{'='*70}\n{nome}\n{'='*70}")
    ja_existentes = sorted(saida.glob("modulo_real_idx*.md"))
    real_encontrados = len(ja_existentes)
    print(f"  ja existentes: {real_encontrados} ({[p.name for p in ja_existentes]})")
    if real_encontrados >= max_reais:
        print(f"  ja atingiu max_reais={max_reais}, pulando canal.")
        return

    msgs = await videos_ordenados(client, canal_id)
    print(f"  total videos no canal: {len(msgs)}")

    indices_fixos = curso.get("indices_fixos")
    candidatos = [(i, msgs[i]) for i in indices_fixos if i < len(msgs)] if indices_fixos else list(enumerate(msgs[:40]))

    for i, msg in candidatos:
        if real_encontrados >= max_reais:
            break
        destino = saida / f"modulo_real_idx{i:02d}.md"
        if destino.exists():
            continue
        pasta_temp = Path(tempfile.mkdtemp(prefix="analise_dados_"))
        try:
            print(f"  tentando idx{i:02d}...")
            titulo, texto = await baixar_transcrever(client, msg, pasta_temp, model)
            if parece_saudacao(texto):
                print(f"    -> saudacao, pulando: {titulo[:50]}")
                continue
            conteudo = (
                f"# {titulo} — video com conteudo real (indice {i})\n\n"
                f"**Canal:** {nome}\n**Canal ID:** {canal_id}\n"
                f"**Transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n\n"
                + texto + "\n"
            )
            destino.write_text(conteudo, encoding="utf-8")
            print(f"    salvo: {destino}")
            real_encontrados += 1
        except Exception as e:
            print(f"    ERRO idx{i:02d}: {e}")
        finally:
            shutil.rmtree(pasta_temp, ignore_errors=True)

    print(f"Concluido {nome}. {real_encontrados} videos reais no total.")


async def main():
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")
    session_path = str(REPO / "SCRIPTS" / "sessions" / "bit42_mod1")
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for curso in CURSOS:
            await processar_curso(client, model, curso)
    print("\nTop 10 Analise de Dados — rodada concluida.")


if __name__ == "__main__":
    asyncio.run(main())
