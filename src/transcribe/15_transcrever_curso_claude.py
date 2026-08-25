"""
Mesma logica do 14_transcrever_curso_markdown.py, aplicada aos canais
especificos de Claude, para enriquecer a trilha PESSOAL/FORMACAO/CLAUDE.

Uso:
    python 15_transcrever_curso_claude.py
"""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "base14", Path(__file__).parent / "14_transcrever_curso_markdown.py"
)
base14 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base14)

base14.CANAIS = [
    (4302612007, "Claudepro - Rafavoss"),
    (3911198720, "Mestre do Claude - Vinicius Guimaraes"),
    (3989579462, "Claude Academy - Avora AI"),
    (4375620164, "Claude Impressionador"),
    (3489711278, "Elite da IA - Claude - Nathan Lopes"),
    (3931282956, "ClaudePRO - RafaVoss"),
    (3555938361, "The Claude Master Class - From First Prompt to Power User"),
]

if __name__ == "__main__":
    import asyncio

    async def _main():
        from telethon import TelegramClient
        from faster_whisper import WhisperModel

        print(f"Carregando modelo Whisper '{base14.MODELO_WHISPER}'...")
        model = WhisperModel(base14.MODELO_WHISPER, device="cpu", compute_type="int8")

        session_path = str(Path(__file__).resolve().parents[2] / "sessions" / "bit42_claude")
        async with TelegramClient(session_path, base14.API_ID, base14.API_HASH) as client:
            for canal_id, nome_curso in base14.CANAIS:
                try:
                    await base14.processar_canal(client, canal_id, nome_curso, model)
                except Exception as e:
                    print(f"ERRO no canal {canal_id} ({nome_curso}): {e}")
        print("\nConcluido.")

    asyncio.run(_main())
