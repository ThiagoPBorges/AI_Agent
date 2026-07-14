# CLAUDE.md — Agente de IA sobre Candidatos (Eleição 2026)

Este arquivo orienta o Claude Code (e qualquer colaborador) sobre o contexto, a arquitetura e o roadmap deste projeto.

## Visão Geral

Agente de IA que informa sobre candidatos políticos brasileiros, combinando:

1. Base de dados estruturada sobre candidatos (biografia, partido, propostas)
2. Agregação de notícias relacionadas
3. Um agente conversacional que responde perguntas usando essas fontes

**Fase atual do foco:** Eleição Presidencial 2026 (Brasil)
**Próxima fase:** expansão para outros cargos/candidatos (governadores, senadores, deputados)

## Stack

- **Backend:** Django
- **Banco de dados:** SQLite (dev) — considerar Postgres para produção
- **Segredos:** `.env` (chaves de API de LLM e de notícias — nunca commitar)
- **Agente de IA:** API da Anthropic (Claude) via `/v1/messages`

## Estrutura de pastas sugerida

```
projeto/
├── candidatos/       # app Django: modelos e dados de candidatos
├── noticias/         # app Django: coleta e armazenamento de notícias
├── agente/           # lógica do agente de IA (RAG, prompts, chamadas à API)
├── api/               # endpoints REST
├── scripts/          # scripts de ingestão/coleta (scrapers, importadores)
└── core/              # settings, urls, config geral do projeto
```

## Roadmap

### Fase 0 — Setup do projeto

- [ ] Criar projeto Django e apps (`candidatos`, `noticias`, `agente`, `api`)
- [ ] Configurar `.env` e `requirements.txt`
- [ ] Configurar banco de dados e migrations iniciais

### Fase 1 — Dados dos candidatos à Presidência 2026

- [ ] Modelar `Candidato` (nome, partido, coligação, vice, propostas, biografia, redes sociais, foto)
- [ ] Definir fontes de dados: TSE (dados abertos / DivulgaCandContas), sites oficiais, Wikipedia
- [ ] Script de ingestão inicial (manual ou scraper) para os pré-candidatos já conhecidos
- [ ] Estruturar as propostas de forma que sirvam de base de conhecimento para o agente

### Fase 2 — Agregador de notícias

- [ ] Integrar fontes de notícias (RSS de portais BR, NewsAPI/GNews ou similar)
- [ ] Job periódico de coleta (Celery + cron, ou management command agendado)
- [ ] Associar cada notícia ao(s) candidato(s) mencionado(s)
- [ ] Deduplicação e resumo automático (via LLM) das notícias coletadas

### Fase 3 — Agente de IA

- [ ] Definir o papel do agente: informativo e neutro, não opinativo — sem tomar posição entre candidatos
- [ ] Montar RAG: base vetorial com propostas + biografias + notícias
- [ ] Escrever o system prompt com regras claras de imparcialidade e citação de fontes
- [ ] Endpoint de chat (`api/agente/chat`) integrando a API da Anthropic
- [ ] Fallback/aviso quando a informação não estiver verificada ou for opinião de terceiros

### Fase 4 — Interface

- [ ] Interface de chat (Django templates ou API para SPA separada)
- [ ] Página de comparação lado a lado entre candidatos
- [ ] Exibir fontes/citações junto de cada resposta do agente

### Fase 5 — Expansão para outros candidatos

- [ ] Generalizar o modelo `Candidato` para suportar múltiplos cargos (governador, senador, deputado federal/estadual)
- [ ] Adaptar coleta de notícias e propostas para os novos níveis
- [ ] Suportar filtro por estado/cargo na interface e no agente

## Diretrizes importantes

- **Neutralidade política:** o agente deve apresentar informações e propostas de forma equilibrada, sem favorecer nenhum candidato. Sempre citar a fonte de cada informação.
- **Fact-checking:** sinalizar claramente quando uma informação é opinião, boato ou não verificada, em vez de fato confirmado.
- **Atualização de dados:** candidaturas podem mudar até o registro oficial no TSE (previsto para ~agosto de 2026) — o modelo de dados deve suportar atualizações frequentes.
- **LGPD:** cuidado ao armazenar dados pessoais de terceiros (jornalistas citados, eleitores em comentários, etc.).
- **Segurança:** nunca commitar `.env`; chaves de API sempre via variável de ambiente.

## Notas para o Claude Code

- Seguir a estrutura de apps Django ao gerar código novo.
- Escrever testes unitários para models e views críticas (especialmente ingestão de dados e respostas do agente).
- Ao trabalhar no agente, priorizar respostas rastreáveis (com fonte) sobre respostas "criativas".
