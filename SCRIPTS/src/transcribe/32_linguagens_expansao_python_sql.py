"""
ETAPA DE MATERIA-PRIMA (nao produz notebook nem faz comparacao entre cursos). Baixa e
transcreve o MODULO 1 (primeiro video real, sem saudacao/pitch) dos cursos de SQL e Python
que faltavam mapear na area LINGUAGENS, apos varredura do corpus classificado em 2026-09-01
(confirmado com o Luiz - ver docs/prioridade.md e config/areas.yaml, subareas sql/python):

- SQL pendentes (ja estavam no areas.yaml mas nunca foram transcritos):
  The Complete SQL and Power BI Bootcamp, Query GA4 Data In Google BigQuery
- Python novos (achados na varredura e confirmados pelo Luiz):
  Python 3 Basico ao Avancado-Luiz Otavio Miranda, Python Fundamentos-Bruce Fonseca,
  Python Office-Automacoes, 100 Days of Code Python Pro Bootcamp,
  Aprendendo Python Intermediario-ASIMOV

max_reais=1 (so o modulo 1) - regra do fluxo "modulo por modulo": so libera o modulo 2 depois
que o Luiz confirmar que estudou o 1. Diferente dos scripts anteriores (30/31) que usavam
max_reais=10 por decisao pontual da epoca.

ATENCAO (Power BI Bootcamp): por scopo_visualizacao do areas.yaml, esse curso deve ser
transcrito so pela parte de SQL, sem cobrir Power BI/BI. Como aqui so pegamos 1 video (o
primeiro real), revisar manualmente se ele cai em conteudo de SQL ou de Power BI antes de
incluir na sintese - se cair em Power BI, pular pro proximo indice manualmente.

Resume automatico: pula qualquer indice cujo arquivo de destino ja existe (permite matar e
relancar sem perder progresso).
Salva em TRANSCRICOES/LINGUAGENS/CURSO_NN_.../modulo_real_idxNN.md

PROXIMO PASSO (manual, fora deste script): depois que todos os cursos abaixo tiverem seu
modulo 1, ler o conteudo de todos (SQL de um lado, Python de outro - NAO misturar) e escrever
TRANSCRICOES/LINGUAGENS/UNIFICADO/SINTESE_SQL.md (atualizar a existente) e
TRANSCRICOES/LINGUAGENS/UNIFICADO/SINTESE_PYTHON.md (nova) separadamente. So depois rodar
FORMACOES/rebuild_area_notebook.py. Ver docs/WORKFLOW_UNIFICACAO.md.

IMPORTANTE: usa a MESMA sessao Telethon (sessions/bit42_mod1) de todos os outros scripts de
transcribe/ - NAO rodar em paralelo com outro script de transcribe/ ativo (SQLite da sessao
trava). Rodar so depois que o job anterior (31_analise_dados_top10.py) terminar.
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
        "canal_id": 3601747280,
        "nome": "The Complete SQL and Power BI Bootcamp",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_07_SQL_PowerBI_Bootcamp",
        "max_reais": 1,
        "nota": "revisar manualmente se o video pego e de SQL ou de Power BI (so SQL entra na sintese)",
    },
    {
        "canal_id": 2773308970,
        "nome": "Query GA4 Data In Google BigQuery",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_08_Query_GA4_BigQuery",
        "max_reais": 1,
    },
    {
        "canal_id": 1583635425,
        "nome": "Python 3 do Basico Ao Avancado, com projetos reais - Luiz Otavio Miranda-2022",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_09_Python_Basico_Avancado_LuizOtavioMiranda",
        "max_reais": 1,
    },
    {
        "canal_id": 3862849432,
        "nome": "#10 Python Fundamentos - Comunidade Bruce Fonseca",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_10_Python_Fundamentos_BruceFonseca",
        "max_reais": 1,
    },
    {
        "canal_id": 3741980892,
        "nome": "#10 [TRILHA] Python Office - Automacoes com Python",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_11_Python_Office_Automacoes",
        "max_reais": 1,
    },
    {
        "canal_id": 1726484056,
        "nome": "100 Days of Code - The Complete Python Pro Bootcamp",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_12_100_Days_Of_Code_Python",
        "max_reais": 1,
    },
    {
        "canal_id": 2484472054,
        "nome": "APRENDENDO PYTHON CONCEITOS INTERMEDIARIOS - ASIMOV",
        "pasta": REPO / "TRANSCRICOES" / "LINGUAGENS" / "CURSO_13_Python_Intermediario_Asimov",
        "max_reais": 1,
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
    if curso.get("nota"):
        print(f"  NOTA: {curso['nota']}")
    ja_existentes = sorted(saida.glob("modulo_real_idx*.md"))
    real_encontrados = len(ja_existentes)
    print(f"  ja existentes: {real_encontrados} ({[p.name for p in ja_existentes]})")
    if real_encontrados >= max_reais:
        print(f"  ja atingiu max_reais={max_reais}, pulando canal.")
        return

    msgs = await videos_ordenados(client, canal_id)
    print(f"  total videos no canal: {len(msgs)}")

    for i, msg in enumerate(msgs[:40]):
        if real_encontrados >= max_reais:
            break
        destino = saida / f"modulo_real_idx{i:02d}.md"
        if destino.exists():
            continue
        pasta_temp = Path(tempfile.mkdtemp(prefix="ling_exp_"))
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

    print(f"Concluido {nome}. {real_encontrados} video(s) real(is) no total.")


async def main():
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")
    session_path = str(REPO / "SCRIPTS" / "sessions" / "bit42_mod1")
    async with TelegramClient(session_path, API_ID, API_HASH) as client:
        for curso in CURSOS:
            await processar_curso(client, model, curso)
    print("\nExpansao Linguagens (SQL pendente + Python novo) — modulo 1 concluido.")


if __name__ == "__main__":
    asyncio.run(main())
