"""
Varre canais mapeados buscando mensagens com links (t.me/) sobre
paternidade, puerperio, pai presente, bebê, gestação.

Prioridade 1: Outros / Comportamento / Saúde (35 canais)
Prioridade 2: Negócios / Marketing Digital (93 canais) — infoprodutores frequentemente
              linkam outros canais

Resultado salvo em: scan_paternidade_resultado.txt
"""

import os, asyncio, re, sys
sys.stdout.reconfigure(encoding="utf-8")
from dotenv import load_dotenv
from telethon import TelegramClient

load_dotenv()
from pathlib import Path
SESSIONS_DIR = Path(__file__).resolve().parents[2] / "sessions"
API_ID   = int(os.getenv("TELEGRAM_API_ID"))
API_HASH = os.getenv("TELEGRAM_API_HASH")

# Canais priorizados: Outros / Comportamento / Saúde
CANAIS_P1 = [
    (3133579174, "Cozinha Descomplicada - Érika Baldiotti"),
    (2674008697, "Meu Incrível Filhote - Papo Cão"),
    (3282067583, "Poker Master - Yuki Academy"),
    (3325545892, "Anunciando Imóveis - David Rocha"),
    (3201585078, "Dominando Imóveis Caixa - Jorge Kodama"),
    (3341484536, "Lucrando com Automóveis - Lerry Granville"),
    (3353923326, "Liderança de Alta Performance - G4 Educação"),
    (3451349901, "Academia da Carne - Friboi"),
    (2567775994, "CIMT 2025 - Corpo Inteligente Mindset Trincado"),
    (2543893723, "Treino Positivo 2"),
    (2081972610, "Academia Online de Muay Thai (RFA)"),
    (2009444772, "Academia Start Blog - Cris Franklin"),
    (2104553712, "Academia do Importador (ATUALIZADO)"),
    (2404079804, "Corpo Forte Com Calistenia"),
    (2528565106, "Cultivo de Pastagem e Nutrição de Bovinos"),
    (1895754205, "Curso de Treino 2022 - Leandro Twin"),
    (2053197630, "Formação em Neurociência do Comportamento - Andrei Mayer"),
    (2838292877, "Hipnose, Meditação e Neurociência - Sofia Bauer"),
    (2573418376, "Introdução à Psicanálise Freudiana"),
    (1975292062, "Introdução à Neurociência e nutrição comportamental"),
    (1903727483, "Introdução à Neurociência e nutrição comportamental - Cópia"),
    (1672130139, "Liderança - Aprenda a ser um Líder de Verdade"),
    (1787488138, "Mindset Outlier - Thiago Finch"),
    (1681646701, "NUTRIÇÃO E HIPERTROFIA MUSCULAR"),
    (1223754283, "NUTRIÇÃO E HIPERTROFIA MUSCULAR #Saúde"),
    (2752991213, "Neurociência das Emoções e dos Sentimentos"),
    (2417511811, "Neurociência do Aprendizado"),
    (2504546332, "Neurociência Descomplicada - Dani Pedrosa"),
    (1765788064, "Produtividade máxima com VS Code"),
    (2116442006, "Prolegômenos à academia de lógica - Victor Victorelli"),
    (3143591851, "Rob Goyette - Fast Revenue Coaching 2"),
    (1607498464, "Treino de Calistenia"),
    (1863091031, "Treino de Calistenia #Esporte #Treino"),
    (2117869793, "Neurociência e Comportamento De Verdade"),
    (1332449326, "Psicologia livros"),
    (1542344302, "Trabalhando a inteligência emocional com os filhos"),
]

KEYWORDS_PATER = [
    # Paternidade direta
    "paternidade", "paterniidade", "pai presente", "pai de primeira",
    "primeiro filho", "primeira vez pai", "marido presente",
    # Puerperio / gestação
    "puerperio", "puerpério", "gestação", "gestante", "gravidez", "grávida",
    "bebê", "bebe", "recém-nascido", "recem nascido", "newborn",
    "maternidade", "maternagem", "pré-natal", "prenatal",
    # Parentalidade
    "parentalidade", "parentesco", "cuidar do filho", "cuidado do bebê",
    "amamentação", "amamentacao", "licença paternidade", "licença maternidade",
    "choro do bebê", "sono do bebê", "sono do bebe",
]

# Regex para capturar links Telegram
RE_TLINK = re.compile(r"(?:https?://)?t\.me/[\w+/]+", re.IGNORECASE)

async def scan_canal(client, canal_id, canal_nome, limite=300):
    links_encontrados = []
    mensagens_relevantes = []
    total_lidas = 0

    try:
        async for msg in client.iter_messages(canal_id, limit=limite):
            texto = (msg.text or "").strip()
            if not texto:
                continue
            total_lidas += 1
            texto_lower = texto.lower()

            hits_kw = [kw for kw in KEYWORDS_PATER if kw in texto_lower]
            links = RE_TLINK.findall(texto)

            if hits_kw or links:
                mensagens_relevantes.append({
                    "id":    msg.id,
                    "data":  msg.date.strftime("%Y-%m-%d"),
                    "hits":  hits_kw,
                    "links": links,
                    "texto": texto[:500],
                })
                links_encontrados.extend(links)

    except Exception as e:
        print(f"  ❌ Erro em {canal_nome}: {e}")

    print(f"  {canal_nome[:55]:<55} | lidas={total_lidas:>4} | hits={len(mensagens_relevantes):>3} | links={len(links_encontrados):>3}")
    return mensagens_relevantes


async def main():
    output = "scan_paternidade_resultado.txt"

    async with TelegramClient(str(SESSIONS_DIR / "bit42"), API_ID, API_HASH) as client:
        print(f"\n{'='*70}")
        print("  SCAN: Paternidade / Puerperio / Pai Presente")
        print(f"  Canais: {len(CANAIS_P1)} | Limite por canal: 300 mensagens")
        print(f"{'='*70}\n")

        with open(output, "w", encoding="utf-8") as f:
            f.write("SCAN: PATERNIDADE / PUERPERIO / PAI PRESENTE\n")
            f.write("=" * 70 + "\n\n")

            todos_links = []

            for canal_id, canal_nome in CANAIS_P1:
                resultados = await scan_canal(client, canal_id, canal_nome)

                if resultados:
                    f.write(f"\n{'='*70}\n")
                    f.write(f"CANAL: {canal_nome}\n")
                    f.write(f"{'='*70}\n\n")

                    for item in resultados:
                        f.write(f"[{item['data']}] msg_id={item['id']}\n")
                        if item["hits"]:
                            f.write(f"Keywords: {', '.join(item['hits'])}\n")
                        if item["links"]:
                            f.write(f"Links:    {', '.join(item['links'])}\n")
                            todos_links.extend(item["links"])
                        f.write(f"{item['texto']}\n")
                        f.write("-" * 50 + "\n\n")

            # Sumário de links únicos
            links_unicos = sorted(set(todos_links))
            f.write(f"\n{'='*70}\n")
            f.write(f"LINKS TELEGRAM ÚNICOS ENCONTRADOS ({len(links_unicos)})\n")
            f.write(f"{'='*70}\n")
            for lnk in links_unicos:
                f.write(f"  {lnk}\n")

    print(f"\n✅ Resultado salvo em: {output}")
    print(f"   Links únicos encontrados: {len(links_unicos) if 'links_unicos' in dir() else '?'}")


asyncio.run(main())
