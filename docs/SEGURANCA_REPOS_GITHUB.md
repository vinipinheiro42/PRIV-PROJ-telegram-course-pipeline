# Checklist de segurança antes de usar um repositório GitHub

Regra global (não só deste projeto — vale para qualquer repo clonado, aqui ou em `profissional/`/Permaneo): **nenhum repositório de terceiros entra no fluxo de estudo/código antes de passar por esta varredura.** Primeiro segurança, depois conteúdo.

## 1. Varredura estática (antes de rodar qualquer coisa)

- **Prompt injection**: instruções ocultas em README, comentários, docs, workflows do GitHub Actions, texto invisível/disfarçado em issues ou PRs linkados, tentando manipular um agente de IA que leia o repo.
- **Supply chain**: dependências (`package.json`, `requirements.txt`, `Cargo.toml`, etc.) por typosquatting, scripts de pós-instalação (`postinstall`, hooks de build), binários pré-compilados sem fonte, download de URLs externas durante build/install.
- **Vazamento de dados**: telemetria não documentada, chamadas de rede para hosts desconhecidos, coleta de dados do ambiente/usuário, credenciais hardcoded, exfiltração via analytics.
- **Reputação/histórico**: maintainer e idade do repo, atividade recente, red flags de conta nova com muitos stars, licença.

## 2. Isolamento de execução (reforço via [ai-jail](https://github.com/akitaonrails/ai-jail))

O `ai-jail` é sandbox Linux/macOS (bubblewrap/Landlock/seccomp e `sandbox-exec`) — não roda nativo no Windows, mas o **princípio** vale sempre que for necessário *executar* código de um repo não confiável (não apenas ler):

- **Nunca rodar com credenciais reais** do ambiente principal — sem `.env` real, sem chaves de API, sem tokens montados.
- **Sem rede por padrão** — só liberar acesso à internet se o próprio propósito do teste exigir, e mesmo assim, isolado.
- **Home/diretório descartável** — rodar em pasta temporária ou clone isolado, nunca direto no workspace com outros dados sensíveis ao lado.
- **No Windows, equivalente prático**: WSL2 com distro descartável, container Docker sem mount de credenciais, ou VM — nunca rodar `pip install` / `npm install` / scripts de build direto na máquina principal sem passar pela varredura da seção 1 primeiro.
- Princípio geral do ai-jail que vale aqui: *menor privilégio por padrão, opt-in explícito para qualquer coisa sensível* (rede, GPU, credenciais, disco fora do sandbox).

## 3. Só depois da varredura

Reportar o achado (mesmo que seja "nada suspeito") e só então seguir para o conteúdo do repo — extrair trechos de código, ler documentação técnica, ou usá-lo como referência para enriquecer os módulos de estudo.

---

**Por quê:** decisão do Luiz em 2026-08-31 ao abrir a frente de enriquecer os estudos do Telegram Pipeline com repositórios GitHub reais (`GITHUB_REPOS/`) — regra é global, não específica deste projeto.
