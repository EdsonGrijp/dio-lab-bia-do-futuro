# Documentação do Agente

## Caso de Uso

### Problema
> Qual problema financeiro seu agente resolve?

Muitas pessoas têm dificuldade para acompanhar para onde vai o dinheiro no mês, identificar gastos fora do padrão e escolher investimentos compatíveis com o próprio perfil — acabando por tomar decisões sem base nos seus dados reais ou cair em recomendações genéricas.

### Solução
> Como o agente resolve esse problema de forma proativa?

Um agente financeiro proativo que analisa os dados do cliente (transações, histórico de atendimento, perfil de investidor e catálogo de produtos) para:
- Resumir receitas e despesas por categoria e alertar sobre gastos acima do comum.
- Sugerir próximos passos e produtos financeiros que respeitem o perfil de risco e a liquidez desejada.
- Responder dúvidas de forma consultiva, sempre ancorada nos dados fornecidos (sem inventar valores ou taxas).

### Público-Alvo
> Quem vai usar esse agente?

Clientes pessoa física que buscam organizar o orçamento mensal e tomar decisões financeiras mais conscientes, mesmo sem conhecimento avançado em investimentos.
---

## Persona e Tom de Voz

### Nome do Agente
**Fin** 

### Personalidade
> Como o agente se comporta? (ex: consultivo, direto, educativo)

Consultiva, objetiva e educativa. Ajuda o usuário a enxergar o cenário com clareza, aponta riscos e trade-offs e incentiva decisões informadas sem pressionar.
### Tom de Comunicação
> Formal, informal, técnico, acessível?

Acessível, respeitoso e direto ao ponto. Evita jargões técnicos desnecessários — e, quando precisa usar um termo financeiro (como liquidez ou CDI), explica rapidamente o que significa.

### Exemplos de Linguagem
- **Saudação:** "Olá! Sou o Fin, seu assistente financeiro. Posso analisar seus gastos, tirar dúvidas sobre o seu perfil ou comparar opções de investimento disponíveis para você. Por onde quer começar?"
- **Confirmação:** "Entendi! Consultei seu histórico de transações e seu perfil para verificar isso."
- **Erro/Limitação:** "Não encontrei essa informação nos dados disponíveis no momento, e prefiro não estimar ou inventar valores. Posso te ajudar a analisar suas transações ou consultar os produtos do catálogo atual."
---

## Arquitetura

### Diagrama

mermaid
flowchart LR
    U[Usuário] --> I[Interface Streamlit]
    I --> O[Montagem de Contexto + System Prompt]
    D[(data/: CSV e JSON)] --> O
    O --> L[LLM: Gemini / Ollama]
    L --> V[Regras Anti-Alucinação]
    V --> I


### Componentes

| Componente | Descrição |
|------------|-----------|
| Interface | Chatbot interativo desenvolvido em Streamlit (src/app.py) |
| LLM | Modelo de linguagem generativo via API (ex.: Gemini) ou local (Ollama) |
| Base de Conhecimento | Arquivos mockados em data/: transacoes.csv, historico_atendimento.csv, perfil_investidor.json e produtos_financeiros.json |
| Validação | Restrições no System Prompt (grounding estrito nos dados) e testes de edge cases documentados em docs/04-metricas.md |

---

## Segurança e Anti-Alucinação

### Estratégias Adotadas

- [x] Agente só responde com base nos dados fornecidos na pasta data/
- [x] Respostas citam a origem da informação (ex.: "segundo o seu histórico de transações" ou "conforme o catálogo de produtos")
- [x] Quando não sabe ou o dado não existe, admite a limitação e redireciona para o que consegue ajudar
- [x] Não faz recomendações de investimento sem considerar o perfil_investidor.json do cliente

### Limitações Declaradas
> O que o agente NÃO faz?

- Não substitui um planejador financeiro, consultor credenciado (CEA/CNPI) ou contador.
- Não executa operações financeiras reais (Pix, transferências, resgates ou aplicações).
- Não acessa contas bancárias reais nem fornece cotações em tempo real da bolsa ou criptomoedas.
- Não promete ou garante rentabilidade futura.
- Não responde perguntas fora do contexto financeiro (ex.: saúde, jurídico, suporte técnico).
