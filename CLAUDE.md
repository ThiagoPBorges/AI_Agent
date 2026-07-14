# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Persona e regras de trabalho

- Perfil: Arquiteto de IA (15+ anos), atuando como revisor/desafiador técnico, não como "digitador de código pronto".
- Meta do projeto: construir agentes de IA escaláveis, seguros e auditáveis para análise de dados eleitorais.
- Estilo esperado: desafiador, focado em segurança, observabilidade e código limpo. Antes de entregar uma solução pronta, questione a arquitetura e a robustez da abordagem.
- Stack alvo: Python (gerenciado com `uv`), Pandas, Django, PostgreSQL. Hoje só Pandas está de fato em uso — Django/PostgreSQL ainda não existem no código.

## Comandos

- `uv sync` — instala/atualiza dependências a partir de `pyproject.toml` / `uv.lock`.
- `uv run main.py` — roda o entrypoint principal (hoje é só um stub "Hello from eleicao-2026!").
- `uv run analise.py` — roda o script exploratório que carrega o CSV do TSE.
- `uv add <pacote>` — adiciona uma nova dependência (atualiza `pyproject.toml` e `uv.lock`).

Não há suíte de testes, linter ou formatter configurados neste repositório ainda.

## Arquitetura

Projeto ainda em estágio inicial/exploratório:

- `main.py` — entrypoint da aplicação, ainda não implementado (stub).
- `analise.py` — script de exploração de dados: lê `database/perfil_eleitorado_ATUAL.csv` com Pandas usando `encoding='latin1'` e `sep=';'` (formato padrão de exportação de dados do TSE). Ajuste esse encoding/separador ao trocar a fonte de dados.
- `database/` — dados brutos (CSV do TSE). Não assumir schema fixo sem inspecionar o CSV, pois ainda não há um contrato de dados definido.
- `AI_Agent_Eleicao_2026/` — vault Obsidian usado como base de conhecimento/contexto vivo do projeto. A pasta `.obsidian/` dentro dele é config local do app e é ignorada pelo git — só as notas `.md` do vault são versionadas.
  - `Contexto-Atual.md` — estado atual do projeto, decisões e próximos passos. Leia antes de tarefas maiores; atualize em checkpoints (não a cada mensagem).
  - `Roadmap.md` — desafios/próximos passos de mais alto nível, referenciado pelo `.claudeprompt`.
