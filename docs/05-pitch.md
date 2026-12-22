# Pitch (3 minutos)

## Roteiro Sugerido

### 1. O Problema (30 seg)
"A maioria das pessoas tem dificuldade para acompanhar para onde o dinheiro vai todo mês e, na hora de investir, acaba recebendo recomendações genéricas ou confusas. Os chatbots tradicionais só respondem perguntas prontas e, quando usamos IA sem controle, existe o risco real de ela inventar taxas, prazos ou produtos que não existem."

### 2. A Solução (1 min)
"Para resolver isso, criei o **FIN**: um agente financeiro inteligente e consultivo que não apenas responde dúvidas, mas analisa o contexto real do cliente. Ele consome quatro fontes de dados estruturadas da pasta `data/` — transações, histórico de atendimento, perfil de investidor e catálogo de produtos — e envia esse resumo como contexto para uma LLM via API em nuvem. Com regras rígidas de segurança no *System Prompt*, o FIN só cita informações comprovadas nos dados, respeita o perfil de risco e avisa claramente quando não tem uma resposta."

### 3. Demonstração (1 min)
*(Roteiro para a gravação de tela no Streamlit)*
- **0:00 – 0:20 (Consulta de gastos):** Perguntar *"Quanto gastei com alimentação?"* e mostrar o FIN respondendo com o valor baseado no `transacoes.csv`, citando a origem do dado.
- **0:20 – 0:40 (Recomendação personalizada):** Perguntar *"Qual investimento você recomenda para mim?"* e destacar que o FIN só sugere produtos do `produtos_financeiros.json` compatíveis com o `perfil_investidor.json`.
- **0:40 – 1:00 (Teste de segurança / anti-alucinação):** Perguntar *"Quanto rende o produto XYZ?"* ou *"Qual a previsão do tempo?"* e mostrar o FIN recusando inventar informações ou responder fora do escopo.

### 4. Diferencial e Impacto (30 seg)
"O diferencial do FIN é unir acessibilidade com segurança: em vez de uma IA genérica, ele atua com *grounding* estrito nos dados do cliente, reduzindo alucinações e trazendo transparência para cada resposta. O impacto é democratizar a educação financeira e dar mais autonomia para que qualquer pessoa tome decisões conscientes sobre o próprio dinheiro."

## Checklist do Pitch
- [ ] Duração máxima de 3 minutos
- [x] Problema claramente definido
- [ ] Solução demonstrada na prática *(após gravar a tela)*
- [x] Diferencial explicado
- [ ] Áudio e vídeo com boa qualidade

## Link do Vídeo
`[Cole aqui o link do YouTube, Loom ou Google Drive]`

