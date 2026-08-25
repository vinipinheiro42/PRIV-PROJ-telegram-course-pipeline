"""
Transcreve APENAS o modulo 1 (primeiro video) dos 3 canais de
llm_fundamentos + deep_learning, para comparar antes de decidir
se vale transcrever o curso inteiro (ex: PyTorch Bootcamp tem 351 videos).

Salva em: PESSOAL/TRANSCRICAO/<NOME_CURSO>/modulo_01.md
"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "mod1_base", Path(__file__).parent / "18_transcrever_modulo1.py"
)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

base.CANAIS = [
    (2104191689, "Do Zero ao Whatsapp - Integracao com ChatGPT - Reginaldo Santos"),
    (3465984959, "Intro to LLM Security - OWASP Top 10 for LLM"),
    (2218696119, "PyTorch for Deep Learning Bootcamp - Daniel Bourke"),
]

if __name__ == "__main__":
    import asyncio
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    async def _main():
        print(f"Carregando modelo Whisper '{base.MODELO_WHISPER}'...")
        model = WhisperModel(base.MODELO_WHISPER, device="cpu", compute_type="int8")
        session_path = str(Path(__file__).resolve().parents[2] / "sessions" / "bit42_mod1_llmdl")
        async with TelegramClient(session_path, base.API_ID, base.API_HASH) as client:
            for canal_id, nome_curso in base.CANAIS:
                print(f"\n{'='*70}\n{nome_curso}\n{'='*70}")
                pasta_saida = base.SAIDA_BASE / base.slug(nome_curso)
                pasta_saida.mkdir(parents=True, exist_ok=True)
                arquivo_md = pasta_saida / "modulo_01.md"
                import tempfile, shutil
                from datetime import datetime
                pasta_temp = Path(tempfile.mkdtemp(prefix="mod1_"))
                try:
                    resultado = await base.primeiro_video(client, canal_id, pasta_temp)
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
        print("\nConcluido modulo 1 llm/dl.")

    asyncio.run(_main())
