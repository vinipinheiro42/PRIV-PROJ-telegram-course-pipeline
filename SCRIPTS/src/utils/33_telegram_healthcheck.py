"""
Verificador de saude da conexao com o Telegram, rodado de hora em hora (via watcher
PowerShell separado, ver docs/prioridade.md atualizacao 2026-09-02).

NAO usa a sessao Telethon (sessions/bit42_mod1) de proposito - abrir uma segunda conexao
autenticada na MESMA sessao enquanto um script de transcribe/ esta rodando causa
"database is locked" (SQLite) ou ate erros de sessao duplicada no lado do Telegram
("Server replied with a wrong session ID"), que foi um dos erros vistos no log da noite de
2026-09-01/02. Em vez disso, testa:

1. Alcancabilidade de rede aos data centers do Telegram (TCP puro, sem handshake MTProto)
2. Alcancabilidade generica de internet (pra distinguir "sem internet" de "so Telegram
   inacessivel")
3. Liveness do pipeline: se ha algum processo de transcribe rodando (tasklist), e ha quanto
   tempo o arquivo .md mais recente em TRANSCRICOES/ foi criado - processo vivo mas sem
   arquivo novo ha muito tempo e sinal de travamento (foi o caso do CURSO_13 na noite de
   2026-09-01/02: 26h rodando, 0 arquivos novos).

Log: SCRIPTS/scratch/logs/telegram_healthcheck.log (append, 1 linha por execucao)
"""
import socket
import subprocess
from pathlib import Path
from datetime import datetime

REPO = Path(__file__).resolve().parents[2].parent
TRANSCRICOES = REPO / "TRANSCRICOES"
LOG = REPO / "SCRIPTS" / "scratch" / "logs" / "telegram_healthcheck.log"

# IPs publicos conhecidos de data centers MTProto do Telegram (DC1-DC5).
TELEGRAM_DCS = [
    ("DC1", "149.154.175.53", 443),
    ("DC2", "149.154.167.51", 443),
    ("DC4", "149.154.167.91", 443),
    ("DC5", "91.108.56.130", 443),
]
INTERNET_PROBES = [
    ("cloudflare-dns", "1.1.1.1", 443),
    ("google-dns", "8.8.8.8", 443),
]


def tcp_check(host, port, timeout=5):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def checar_processo_transcribe():
    try:
        out = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq python.exe"],
            capture_output=True, text=True, timeout=10,
        ).stdout
        return "python.exe" in out
    except Exception:
        return None


def arquivo_mais_recente(pasta):
    mais_recente = None
    for p in pasta.rglob("*.md"):
        mtime = p.stat().st_mtime
        if mais_recente is None or mtime > mais_recente[1]:
            mais_recente = (p, mtime)
    return mais_recente


def main():
    agora = datetime.now()
    dcs_ok = [nome for nome, ip, port in TELEGRAM_DCS if tcp_check(ip, port)]
    internet_ok = [nome for nome, ip, port in INTERNET_PROBES if tcp_check(ip, port)]
    processo_vivo = checar_processo_transcribe()
    recente = arquivo_mais_recente(TRANSCRICOES)

    if recente:
        arq, mtime = recente
        minutos_desde_ultimo = (agora.timestamp() - mtime) / 60
        info_arquivo = f"ultimo_arquivo={arq.name} ha {minutos_desde_ultimo:.0f}min"
    else:
        minutos_desde_ultimo = None
        info_arquivo = "nenhum arquivo .md encontrado"

    if len(internet_ok) == 0:
        status = "SEM_INTERNET"
    elif len(dcs_ok) == 0:
        status = "TELEGRAM_INACESSIVEL"
    elif processo_vivo and minutos_desde_ultimo is not None and minutos_desde_ultimo > 90:
        status = "PIPELINE_TRAVADO"
    else:
        status = "OK"

    linha = (
        f"[{agora.strftime('%Y-%m-%d %H:%M:%S')}] status={status} "
        f"telegram_dcs_ok={len(dcs_ok)}/{len(TELEGRAM_DCS)} ({','.join(dcs_ok) or 'nenhum'}) "
        f"internet_ok={len(internet_ok)}/{len(INTERNET_PROBES)} "
        f"processo_transcribe_vivo={processo_vivo} {info_arquivo}"
    )
    print(linha)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linha + "\n")

    return status


if __name__ == "__main__":
    main()
