# Contexto Atual

Nota viva do estado do projeto. Atualizada em checkpoints (decisões fechadas, etapas concluídas), não a cada mensagem.

## Estado do projeto

- Repositório em estágio inicial/exploratório. `main.py` é stub, `analise.py` carrega `database/perfil_eleitorado_ATUAL.csv` (dados do TSE, `encoding='latin1'`, `sep=';'`).
- Estrutura de contexto para o Claude Code definida em 2026-07-13: `CLAUDE.md` na raiz (auto-carregado), este vault Obsidian como base de conhecimento viva, `.obsidian/` local ignorado no git.

## Decisões

- 2026-07-13: persona/regras que estavam em `project_context.md` foram absorvidas pelo `CLAUDE.md` (evitar duplicação de contexto).
- 2026-07-13: `Roadmap.md` passou a viver neste vault (antes era `ROADMAP.md` na raiz) para ficar junto do resto do contexto vivo do projeto.

## Próximos passos

- Preencher [[Roadmap]] com os desafios reais (hoje está vazio, é só esqueleto).
- Decidir se `database/*.csv` deve ser versionado no GitHub ou ignorado (pendente de segurança/tamanho de repo).
