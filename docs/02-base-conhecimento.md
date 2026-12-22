# Base de Conhecimento

## Dados Utilizados

Sim, o agente utiliza os arquivos mockados disponíveis na pasta `data/` do repositório, sem necessidade de bases externas ou processamento local pesado:

| Arquivo | Formato | Utilização no Agente |
|---|---|---|
| `historico_atendimento.csv` | CSV | Contextualizar interações anteriores, evitar respostas repetitivas e verificar pendências do cliente |
| `perfil_investidor.json` | JSON | Personalizar recomendações respeitando tolerância a risco, horizonte e objetivos |
| `produtos_financeiros.json` | JSON | Servir como catálogo único para sugerir produtos compatíveis (sem inventar taxas ou liquidez) |
| `transacoes.csv` | CSV | Analisar padrão de gastos, categorias com maior peso e possíveis desvios mensais |

## Adaptações nos Dados

Nesta primeira versão do protótipo, os arquivos da pasta `data/` foram mantidos como base inicial para garantir consistência e reprodutibilidade do Lab. Caso sejam necessários ajustes futuros, o plano é:
- Padronizar datas e valores monetários nos CSVs antes do resumo.
- Adicionar cenários de borda (ex.: mês sem transações ou produto sem liquidez informada) para validar a política anti-alucinação.

## Estratégia de Integração

### Como os dados são carregados?
Os arquivos JSON e CSV são lidos em memória pela aplicação (`src/app.py` com `pandas` e `json`) no início da sessão ou a cada turno relevante, convertidos em um resumo textual estruturado e enviados junto com a conversa para a API em nuvem da LLM (sem banco vetorial ou execução local).

### Como os dados são usados no prompt?
Eles **não** ficam hardcoded dentro do *System Prompt* fixo: são injetados **dinamicamente como bloco de contexto** na mensagem/sessão do usuário (ou em um contexto de referência da conversa), separados das regras de comportamento. Assim, se o cliente ou o catálogo mudar, o comportamento base do agente continua íntegro.

## Exemplo de Contexto Montado

```text
[CONTEXTO DO CLIENTE - FONTE: data/]
Perfil do Investidor:
- Nome: João Silva
- Perfil: Moderado
- Objetivo principal: Reserva e crescimento gradual

Resumo de Transações (transacoes.csv):
- 01/11: Supermercado - R$ 450,00
- 03/11: Streaming - R$ 55,00
- Total de saídas no recorte: [conforme CSV]

Histórico de Atendimento (historico_atendimento.csv):
- Último contato: Dúvida sobre liquidez e resgate antecipado.

Produtos Disponíveis (produtos_financeiros.json):
- Listar apenas nome, categoria, risco, liquidez e regra mínima presentes no JSON.
