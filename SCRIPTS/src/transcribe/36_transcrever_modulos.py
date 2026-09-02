"""
ETAPA 1.4 — transcreve os videos de MODULOS especificos da GRADE, lendo o MAPA_MODULOS.

Diferente dos scripts 28-32 (que pegavam "os N primeiros videos reais de cada curso"), este
transcreve EXATAMENTE os videos que a grade pedagogica pediu, por msg_id. Isso permite a
janela deslizante: rodar so os modulos 1-3, depois so o 4, etc.

Entrada:  TRANSCRICOES/LINGUAGENS/UNIFICADO/MAPA_MODULOS_<subarea>.yaml  (via 35_mapa_modulos.py)
Saida:    TRANSCRICOES/LINGUAGENS/<SUBAREA>/<CURSO>/msg<NNNN>_<slug>.md

DUAS PROTECOES contra o incidente de 2026-09-02 (job rodou 26h sem produzir nada):
  1. TIMEOUT POR VIDEO (--timeout-video, default 45min). Um video que travar em reconexao
     MTProto e abandonado e o job segue para o proximo, em vez de pendurar o run inteiro.
  2. ANTI-SUSPENSAO via SetThreadExecutionState (ES_SYSTEM_REQUIRED | ES_AWAYMODE_REQUIRED).
     A causa raiz do incidente foi a maquina entrar em suspensao S0 (timeout de 10min no AC),
     o que derruba a sessao Telethon no meio. Isso e process-scoped: acaba quando o job acaba,
     nao mexe no perfil de energia do usuario de forma permanente.

Tambem MIGRA transcricoes que ja existem em outro diretorio (ex: ANALISE_DADOS/CURSO_10-13),
casando por codigo unico do video (#FNNN / #BlockNNN) contra a ementa — nunca por titulo,
porque titulo casa errado ("CTRL + E" casa dentro de "CTRL + ESPACO").

Uso:
    python 36_transcrever_modulos.py excel                 # migra + transcreve o que falta
    python 36_transcrever_modulos.py excel --so-migrar     # so migra, nao baixa nada
    python 36_transcrever_modulos.py excel --dry-run       # so mostra o plano
"""

import os
import re
import sys
import time
import shutil
import ctypes
import asyncio
import tempfile
import argparse
import mimetypes
import unicodedata
from pathlib import Path
from datetime import datetime

import yaml
from dotenv import load_dotenv

RAIZ_SCRIPTS = Path(__file__).resolve().parents[2]
RAIZ_REPO = RAIZ_SCRIPTS.parent
TRANSCRICOES = RAIZ_REPO / "TRANSCRICOES"
SESSIONS_DIR = RAIZ_SCRIPTS / "sessions"
LOG_DIR = RAIZ_SCRIPTS / "scratch" / "logs"

load_dotenv(RAIZ_REPO / ".env")
load_dotenv()

MODELO_WHISPER = "base"
SESSION = "bit42_mod1"

# diretorios onde procurar transcricoes pre-existentes para migrar
DIRS_LEGADO = [TRANSCRICOES / "ANALISE_DADOS", TRANSCRICOES / "ANALISE_DE_DADOS"]

# ---------------------------------------------------------------- anti-suspensao
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_AWAYMODE_REQUIRED = 0x00000040


def manter_acordado(ligar: bool):
    """Impede suspensao/hibernacao enquanto o job roda. Reverte sozinho ao terminar."""
    try:
        if ligar:
            r = ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_AWAYMODE_REQUIRED
            )
            if r == 0:  # away mode pode nao ser suportado; tenta sem ele
                r = ctypes.windll.kernel32.SetThreadExecutionState(
                    ES_CONTINUOUS | ES_SYSTEM_REQUIRED
                )
            return r != 0
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        return True
    except Exception as e:
        print(f"  AVISO: nao consegui aplicar anti-suspensao ({e}). Confira o powercfg manualmente.")
        return False


def slug(texto: str, n: int = 46) -> str:
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    t = re.sub(r"[^\w\s-]", "", t).strip()
    t = re.sub(r"[\s_-]+", "_", t).lower()
    return t[:n].strip("_") or "sem_titulo"


def log(msg: str, arq: Path):
    linha = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    print(linha, flush=True)
    with open(arq, "a", encoding="utf-8") as fh:
        fh.write(linha + "\n")


# ---------------------------------------------------------------- indexacao
def indexar_codigos_ementa(subarea_dir: Path):
    """(canal_id, '#FNNN') -> msg_id, lido das ementas. Fonte de verdade."""
    cod2msg = {}
    ementas = subarea_dir / "EMENTAS"
    if not ementas.exists():
        return cod2msg
    for p in ementas.glob("*.md"):
        if p.name.startswith("_"):
            continue
        cid = p.name.split("_")[0]
        for ln in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*\d+\.\s+\[.*?\]\s+(.*)", ln)
            if not m:
                continue
            msgm = re.search(r"msg (\d+)\)_\s*$", m.group(1))
            codm = re.match(r"(#\w+)", m.group(1))
            if msgm and codm:
                cod2msg[(cid, codm.group(1))] = int(msgm.group(1))
    return cod2msg


def indexar_legado(cod2msg):
    """
    (canal_id, msg_id) -> Path de transcricao pre-existente.

    Casa pelo par (CANAL, CODIGO), nunca pelo codigo sozinho: Impressionador e Curso Completo
    ambos numeram os videos como #FNNN, entao `#F021` existe nos DOIS canais. Casar so por
    codigo migrava transcricao do curso errado (bug detectado em 2026-09-02 antes de rodar).
    O canal vem do proprio cabecalho do arquivo legado (`**Canal ID:** NNNN`), escrito pelos
    scripts 28-32 — e auto-descritivo, nao depende de adivinhar pelo nome da pasta.
    """
    achados = {}
    sem_canal = []
    for base in DIRS_LEGADO:
        if not base.exists():
            continue
        for f in base.rglob("*.md"):
            try:
                cab = f.read_text(encoding="utf-8", errors="ignore")[:600]
            except Exception:
                continue
            cidm = re.search(r"\*\*Canal ID:\*\*\s*(\d+)", cab)
            codm = re.search(r"(#\w+)", cab.split("\n", 1)[0])
            if not codm:
                continue
            if not cidm:
                sem_canal.append(f)
                continue
            chave = (cidm.group(1), codm.group(1))
            if chave in cod2msg:
                achados[(chave[0], cod2msg[chave])] = f
    if sem_canal:
        print(f"  AVISO: {len(sem_canal)} arquivo(s) legado sem '**Canal ID:**' no cabecalho — ignorados para evitar migrar do curso errado:")
        for f in sem_canal[:5]:
            print(f"    {f}")
    return achados


# ---------------------------------------------------------------- transcricao
async def baixar_e_transcrever(client, canal_id, msg_id, model, tmp: Path):
    msgs = await client.get_messages(canal_id, ids=[msg_id])
    if not msgs or msgs[0] is None:
        raise RuntimeError(f"msg {msg_id} nao encontrada no canal {canal_id}")
    msg = msgs[0]
    if not msg.media:
        raise RuntimeError(f"msg {msg_id} nao tem media")
    mime = getattr(msg.media.document, "mime_type", "") or ""
    ext = mimetypes.guess_extension(mime) or ".mp4"
    caminho = tmp / f"{msg_id}{ext}"
    await client.download_media(msg, file=str(caminho))
    mb = caminho.stat().st_size / 1024 / 1024
    segments, _info = model.transcribe(str(caminho), beam_size=5)
    texto = " ".join(seg.text.strip() for seg in segments)
    caminho.unlink(missing_ok=True)
    return (msg.text or "").strip(), texto, mb


def escrever(destino: Path, v, texto_bruto_msg, transcricao, origem):
    destino.parent.mkdir(parents=True, exist_ok=True)
    cab = (
        f"# {v['titulo']}\n\n"
        f"- **curso:** {v['curso']} — canal `{v['canal_id']}`\n"
        f"- **msg_id:** `{v['msg_id']}`\n"
        f"- **capitulo no curso:** {v['capitulo']}\n"
        f"- **modulos da grade que este video alimenta:** {v.get('modulos_completos', v['modulos'])}\n"
        f"- **origem:** {origem}\n"
        f"- **transcrito em:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        f"> Texto original da mensagem: {texto_bruto_msg[:300]}\n\n---\n\n"
    )
    destino.write_text(cab + transcricao + "\n", encoding="utf-8")


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("subarea", choices=["excel"])
    ap.add_argument("--area", default="LINGUAGENS")
    ap.add_argument("--timeout-video", type=int, default=2700, help="segundos por video (default 45min)")
    ap.add_argument("--so-migrar", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    area_dir = TRANSCRICOES / args.area
    mapa_arq = area_dir / "UNIFICADO" / f"MAPA_MODULOS_{args.subarea}.yaml"
    if not mapa_arq.exists():
        sys.exit(f"ERRO: {mapa_arq} nao existe. Rode 35_mapa_modulos.py primeiro.")
    mapa = yaml.safe_load(mapa_arq.read_text(encoding="utf-8"))
    videos = mapa["videos"]

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logf = LOG_DIR / f"transcrever_modulos_{args.subarea}.log"

    saida_base = area_dir / args.subarea.upper()
    cod2msg = indexar_codigos_ementa(area_dir)
    legado = indexar_legado(cod2msg)

    log(f"=== ETAPA 1.4 — {args.subarea} — modulos {mapa['modulos_mapeados']} ===", logf)
    log(f"mapa: {len(videos)} videos | codigos de ementa: {len(cod2msg)} | legado indexado: {len(legado)}", logf)

    a_migrar, a_transcrever, ja_ok = [], [], []
    for v in videos:
        pasta = saida_base / v["pasta"]
        destino = pasta / f"msg{v['msg_id']:04d}_{slug(v['titulo'])}.md"
        v["_destino"] = destino
        if destino.exists():
            ja_ok.append(v)
        elif (str(v["canal_id"]), v["msg_id"]) in legado:
            v["_legado"] = legado[(str(v["canal_id"]), v["msg_id"])]
            a_migrar.append(v)
        else:
            a_transcrever.append(v)

    log(f"ja no destino: {len(ja_ok)} | migrar do legado: {len(a_migrar)} | transcrever: {len(a_transcrever)}", logf)

    if args.dry_run:
        print("\n--- MIGRAR ---")
        for v in a_migrar:
            print(f"  [{v['curso']}] msg{v['msg_id']:>4} {v['titulo'][:44]:<46} <- {v['_legado'].parent.name}/{v['_legado'].name}")
        print("\n--- TRANSCREVER ---")
        for v in a_transcrever:
            print(f"  [{v['curso']}] cap{v['capitulo']:02d} msg{v['msg_id']:>4} mods{v['modulos']} {v['titulo'][:50]}")
        return

    # ---- migracao (barata, sem rede) ----
    for v in a_migrar:
        conteudo = v["_legado"].read_text(encoding="utf-8", errors="ignore")
        corpo = conteudo.split("---\n\n", 1)[-1] if "---\n\n" in conteudo else conteudo
        escrever(v["_destino"], v, conteudo.split("\n", 1)[0][:300], corpo.strip(),
                 f"migrado de `{v['_legado'].relative_to(TRANSCRICOES)}` (transcrito em run anterior)")
        log(f"MIGRADO msg{v['msg_id']:04d} {v['titulo'][:44]}", logf)
    log(f"migracao concluida: {len(a_migrar)} arquivos", logf)

    if args.so_migrar or not a_transcrever:
        log("nada a transcrever (ou --so-migrar). Fim.", logf)
        return

    # ---- transcricao ----
    from telethon import TelegramClient
    from faster_whisper import WhisperModel

    api_id, api_hash = os.getenv("TELEGRAM_API_ID"), os.getenv("TELEGRAM_API_HASH")
    if not api_id or not api_hash:
        sys.exit("ERRO: TELEGRAM_API_ID / TELEGRAM_API_HASH ausentes no .env")

    acordado = manter_acordado(True)
    log(f"anti-suspensao {'ATIVA' if acordado else 'FALHOU'} (SetThreadExecutionState)", logf)
    t0 = time.time()
    ok = falhou = 0
    try:
        log(f"carregando Whisper '{MODELO_WHISPER}' (cpu/int8)...", logf)
        model = WhisperModel(MODELO_WHISPER, device="cpu", compute_type="int8")
        client = TelegramClient(
            str(SESSIONS_DIR / SESSION), int(api_id), api_hash,
            connection_retries=10, retry_delay=5, request_retries=5, timeout=30,
        )
        async with client:
            for i, v in enumerate(a_transcrever, 1):
                tmp = Path(tempfile.mkdtemp(prefix="mod_"))
                try:
                    log(f"[{i}/{len(a_transcrever)}] [{v['curso']}] msg{v['msg_id']:04d} mods{v['modulos']} {v['titulo'][:44]}", logf)
                    bruto, texto, mb = await asyncio.wait_for(
                        baixar_e_transcrever(client, v["canal_id"], v["msg_id"], model, tmp),
                        timeout=args.timeout_video,
                    )
                    escrever(v["_destino"], v, bruto, texto, "transcrito por 36_transcrever_modulos.py")
                    ok += 1
                    log(f"    OK {mb:.0f}MB -> {v['_destino'].name}  ({len(texto)} chars)", logf)
                except asyncio.TimeoutError:
                    falhou += 1
                    log(f"    TIMEOUT apos {args.timeout_video}s — abandonando este video e seguindo", logf)
                except Exception as e:
                    falhou += 1
                    log(f"    ERRO {type(e).__name__}: {e}", logf)
                finally:
                    shutil.rmtree(tmp, ignore_errors=True)
    finally:
        manter_acordado(False)
        dur = (time.time() - t0) / 60
        log(f"=== FIM: {ok} ok, {falhou} falha(s), {dur:.0f}min. Anti-suspensao revertida. ===", logf)
        if falhou:
            log(f"    relance o mesmo comando para retomar (resume por arquivo existente)", logf)


if __name__ == "__main__":
    asyncio.run(main())
