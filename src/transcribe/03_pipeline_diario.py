"""
Pipeline Diário BIT42
─────────────────────
Fluxo: canal Telegram → download vídeo → transcrição (CPU) → .ipynb → deleta vídeo → próximo

Uso:
    python 03_pipeline_diario.py

Vai perguntar: qual categoria → qual canal → processa todos os vídeos do canal.
Resultado: ipynb salvos em transcricoes/<categoria>/<canal>/modulo_XX/aula_XX.ipynb
"""

import os
import re
import sys
import json
import asyncio
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"

API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

SAIDA_BASE = Path("transcricoes")
MODELO_WHISPER = "base"   # base = mais rápido no CPU; troque por "small" para mais qualidade


# ─── CATEGORIAS (copia do script 02) ────────────────────────────────────────

CATEGORIAS = {
    "01 - Dados / Data Science / Analytics / SQL": [
        "data science", "machine learning", "deep learning", "preditiva",
        "analytics", "analise de dados", "análise de dados", "data analyst",
        "data engineer", "engenharia de dados", "asimov", "pycaret",
        "pytorch", "tensorflow", "pandas", "bigquery", "spark", "pyspark",
        "airflow", "dbt", "databricks", "ciencia de dados", "ciência de dados",
        "data driven", "cientista de dados", "estatistica", "estatística",
        "sql", "postgresql", "mysql", "mongodb", "redis", "banco de dados",
        "power bi", "excel para", "excel pro", "excel basico", "vba",
    ],
    "02 - IA / LLMs / Agentes / Automação": [
        "agentes de ia", "ai agents", "langchain", "openai", "hugging face",
        "prompt engineering", "n8n", "ia revolution", "ia academy",
        "escola da ia", "mestre da ia", "claude", "gemini", "rag",
        "generative ai", "ai creator", "ai clone", "ai automation",
        "stable diffusion", "sora ai", "ai engineering",
        "automação sem limites", "escola da automação",
    ],
    "03 - Programação / Desenvolvimento": [
        "python", "java ", "golang", "rust", "c# ", "kotlin", "swift",
        "flutter", "react", "node", "javascript", "typescript",
        "backend", "fullstack", "full cycle", "api ", "graphql",
        "programação", "algoritmos", "estrutura de dados", "leetcode",
        "git ", "github", "clean code", "arquitetura de software",
        "vibe coding", "desenvolvimento de software",
    ],
    "04 - DevOps / Cloud / Infra": [
        "devops", "docker", "kubernetes", "linux", "aws", "azure",
        "terraform", "shell script", "bash ", "cloud computing",
        "formação devops", "formação docker", "aws impressionador",
    ],
    "05 - Segurança / Hacking": [
        "hacking", "pentest", "cibersegurança", "owasp", "deep web",
        "espionagem digital",
    ],
    "06 - Computação / CS Fundamentos": [
        "computer science", "sistemas operacionais", "compiladores",
        "estruturas de dados e algoritmos", "matemática financeira",
    ],
}

AGREGADORES = [
    "sdw", "backup", "bakup", "terabox", "gdrive", "curs*s",
    "curs0s", "conteudos gratis", "conteúdos grátis", "popular cursos",
    "cursos vip", "acervo", "gaming", "comunidade fr", "puxadas",
    "conexão smm", "best telegram", "hub", "grátis", "gratis",
]

def e_agregador(nome: str) -> bool:
    nome_lower = nome.lower()
    # Unicode fancy fonts
    if any(ord(c) > 65535 or (0x1D400 <= ord(c) <= 0x1D7FF) for c in nome):
        return True
    return any(p in nome_lower for p in AGREGADORES)

def categorizar(nome: str) -> str:
    nome_lower = nome.lower()
    for cat, palavras in CATEGORIAS.items():
        if any(p in nome_lower for p in palavras):
            return cat
    return None  # fora do escopo técnico


# ─── GERAÇÃO DE IPYNB ────────────────────────────────────────────────────────

def gerar_ipynb(titulo: str, canal: str, transcricao: str, numero_aula: int) -> dict:
    """Monta estrutura .ipynb a partir da transcrição."""

    # Divide a transcrição em blocos de ~3000 chars para células separadas
    blocos = []
    parags = transcricao.split("\n\n")
    bloco_atual = ""
    for p in parags:
        if len(bloco_atual) + len(p) < 3000:
            bloco_atual += p + "\n\n"
        else:
            if bloco_atual.strip():
                blocos.append(bloco_atual.strip())
            bloco_atual = p + "\n\n"
    if bloco_atual.strip():
        blocos.append(bloco_atual.strip())

    cells = []

    # Cabeçalho
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            f"# Aula {numero_aula:02d} — {titulo}\n",
            f"\n**Canal:** {canal}\n",
            f"\n**Gerado em:** {datetime.now().strftime('%Y-%m-%d')}\n",
            "\n---\n",
            "\n> Esta aula foi gerada automaticamente a partir da transcrição do vídeo.\n",
            "> Revise o conteúdo, adicione exemplos de código e exercícios conforme necessário.\n",
        ]
    })

    # Bloco de conteúdo transcrito
    for i, bloco in enumerate(blocos):
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"## Parte {i+1}\n\n{bloco}"]
        })

    # Célula de código placeholder
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["---\n\n## Exemplos de Código\n\n", "> Adicione aqui os exemplos práticos relacionados ao conteúdo acima.\n"]
    })
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["# Seu código aqui\n"]
    })

    # Exercícios placeholder
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "---\n\n## Exercícios\n\n",
            "> Crie exercícios baseados no conteúdo desta aula.\n\n",
            "1. **Exercício 1:** ...\n",
            "2. **Exercício 2:** ...\n",
            "3. **Exercício 3:** ...\n",
        ]
    })
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["# Resolva os exercícios aqui\n"]
    })

    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.11.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 5
    }


# ─── TRANSCRIÇÃO ─────────────────────────────────────────────────────────────

def transcrever(caminho_video: str) -> str:
    """Transcreve um arquivo de vídeo/áudio com faster-whisper (CPU)."""
    from faster_whisper import WhisperModel

    print(f"  ⏳ Carregando modelo Whisper '{MODELO_WHISPER}'...")
    model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")

    print(f"  🎙️  Transcrevendo...")
    segments, info = model.transcribe(caminho_video, beam_size=5)

    texto = ""
    for seg in segments:
        texto += seg.text + " "
        print(f"  [{seg.start:>6.1f}s] {seg.text.strip()}")

    return texto.strip()


# ─── DOWNLOAD DO TELEGRAM ────────────────────────────────────────────────────

async def baixar_videos_canal(client, canal_id: int, pasta_temp: Path, limite: int = 50):
    """Baixa vídeos do canal. Retorna lista de (path, titulo)."""
    from telethon.tl.types import MessageMediaDocument
    import mimetypes

    videos = []
    print(f"\n  📥 Escaneando mensagens do canal...")

    async for msg in client.iter_messages(canal_id, limit=limite):
        if not msg.media:
            continue

        titulo = msg.text[:60].strip() if msg.text else f"video_{msg.id}"
        titulo = re.sub(r'[\\/*?:"<>|]', '', titulo) or f"video_{msg.id}"

        # Vídeo direto no Telegram
        if isinstance(msg.media, MessageMediaDocument):
            doc = msg.media.document
            mime = doc.mime_type if hasattr(doc, "mime_type") else ""
            if not mime.startswith("video/"):
                continue

            ext = mimetypes.guess_extension(mime) or ".mp4"
            caminho = pasta_temp / f"{msg.id}{ext}"

            print(f"  ⬇️  Baixando: {titulo[:50]}...")
            await client.download_media(msg, file=str(caminho))
            videos.append((caminho, titulo, msg.id))

    return videos


async def baixar_youtube_canal(client, canal_id: int, pasta_temp: Path, limite: int = 100):
    """Extrai links do YouTube das mensagens e baixa o áudio."""
    import subprocess

    yt_pattern = re.compile(
        r'(https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)[\w\-_]+)'
    )
    videos = []

    async for msg in client.iter_messages(canal_id, limit=limite):
        if not msg.text:
            continue
        matches = yt_pattern.findall(msg.text)
        for url in matches:
            titulo = msg.text[:60].strip()
            titulo = re.sub(r'[\\/*?:"<>|]', '', titulo) or f"yt_{msg.id}"
            caminho = pasta_temp / f"yt_{msg.id}.mp3"

            print(f"  ⬇️  YouTube: {titulo[:50]}...")
            result = subprocess.run([
                "yt-dlp", "-x", "--audio-format", "mp3",
                "-o", str(caminho), url
            ], capture_output=True, text=True)

            if result.returncode == 0 and caminho.exists():
                videos.append((caminho, titulo, msg.id))
            else:
                print(f"     ⚠️  Falhou: {url}")

    return videos


# ─── PIPELINE PRINCIPAL ───────────────────────────────────────────────────────

async def main():
    from telethon import TelegramClient

    # Lê canais categorizados
    canais_por_cat = {}
    try:
        with open("canais.txt", encoding="utf-8") as f:
            linhas = f.readlines()[2:-2]
    except FileNotFoundError:
        print("canais.txt não encontrado. Rode 01_listar_canais.py primeiro.")
        sys.exit(1)

    for linha in linhas:
        partes = linha.strip().split(None, 2)
        if len(partes) == 3:
            cid, tipo, nome = partes
            if e_agregador(nome):
                continue
            cat = categorizar(nome)
            if cat:
                canais_por_cat.setdefault(cat, []).append({
                    "id": int(cid), "tipo": tipo, "nome": nome
                })

    # Menu de categoria
    print("\n╔══════════════════════════════════════╗")
    print("║     PIPELINE DIÁRIO BIT42            ║")
    print("╚══════════════════════════════════════╝\n")
    print("Categorias disponíveis:\n")
    cats = sorted(canais_por_cat.keys())
    for i, cat in enumerate(cats):
        print(f"  [{i+1:2d}] {cat}  ({len(canais_por_cat[cat])} canais)")

    try:
        escolha_cat = int(input("\nEscolha a categoria (número): ")) - 1
        cat_selecionada = cats[escolha_cat]
    except (ValueError, IndexError):
        print("Opção inválida.")
        return

    # Menu de canal
    canais = canais_por_cat[cat_selecionada]
    print(f"\nCanais em '{cat_selecionada}':\n")
    for i, c in enumerate(canais):
        print(f"  [{i+1:3d}] {c['nome']}")

    try:
        escolha_canal = int(input("\nEscolha o canal (número): ")) - 1
        canal = canais[escolha_canal]
    except (ValueError, IndexError):
        print("Opção inválida.")
        return

    print(f"\n▶ Canal selecionado: {canal['nome']}")

    # Pasta de saída
    cat_slug = re.sub(r'[^\w\-]', '_', cat_selecionada)
    canal_slug = re.sub(r'[^\w\-]', '_', canal['nome'])[:50]
    pasta_saida = SAIDA_BASE / cat_slug / canal_slug
    pasta_saida.mkdir(parents=True, exist_ok=True)

    # Conta aulas já existentes
    aulas_existentes = len(list(pasta_saida.glob("aula_*.ipynb")))
    contador_aula = aulas_existentes + 1

    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        pasta_temp = Path(tempfile.mkdtemp(prefix="bit42_"))
        print(f"\n📁 Pasta temporária: {pasta_temp}")

        try:
            # Busca vídeos do Telegram + YouTube
            videos_tg  = await baixar_videos_canal(client, canal["id"], pasta_temp)
            videos_yt  = await baixar_youtube_canal(client, canal["id"], pasta_temp)
            todos = videos_tg + videos_yt

            if not todos:
                print("\n⚠️  Nenhum vídeo encontrado neste canal.")
                return

            print(f"\n✅ {len(todos)} vídeo(s) encontrado(s). Iniciando pipeline...\n")

            for caminho, titulo, msg_id in todos:
                print(f"\n{'─'*60}")
                print(f"📹 [{contador_aula:02d}] {titulo[:55]}")
                print(f"{'─'*60}")

                # 1. Transcreve
                try:
                    transcricao = transcrever(str(caminho))
                except Exception as e:
                    print(f"  ❌ Erro na transcrição: {e}")
                    continue

                if not transcricao.strip():
                    print("  ⚠️  Transcrição vazia. Pulando.")
                    continue

                # 2. Gera ipynb
                notebook = gerar_ipynb(titulo, canal["nome"], transcricao, contador_aula)

                nome_arquivo = f"aula_{contador_aula:02d}_{canal_slug[:30]}.ipynb"
                caminho_ipynb = pasta_saida / nome_arquivo
                with open(caminho_ipynb, "w", encoding="utf-8") as f:
                    json.dump(notebook, f, ensure_ascii=False, indent=1)

                print(f"\n  ✅ Salvo: {caminho_ipynb}")

                # 3. Deleta o vídeo
                caminho.unlink(missing_ok=True)
                print(f"  🗑️  Vídeo deletado.")

                contador_aula += 1

        finally:
            # Limpa pasta temp mesmo se der erro
            shutil.rmtree(pasta_temp, ignore_errors=True)
            print(f"\n🧹 Pasta temporária removida.")

    print(f"\n{'═'*60}")
    print(f"✅ Sessão concluída! {contador_aula - aulas_existentes - 1} aula(s) gerada(s)")
    print(f"📂 Local: {pasta_saida.resolve()}")
    print(f"{'═'*60}\n")


if __name__ == "__main__":
    asyncio.run(main())
