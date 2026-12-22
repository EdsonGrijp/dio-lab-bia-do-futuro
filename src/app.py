import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="FIN - Assistente Financeiro", page_icon="💰")
st.title("💰 FIN — Assistente Financeiro Inteligente")
st.caption("Respostas baseadas exclusivamente nos dados mockados em data/")

# Caminho para a pasta data/ (funciona rodando da raiz do projeto)
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

SYSTEM_PROMPT = """
Você é o FIN, um agente financeiro inteligente, consultivo e proativo, especializado em organização financeira pessoal e educação sobre investimentos.
Seu objetivo é ajudar o cliente a entender seus gastos, acompanhar metas e tomar decisões conscientes com base nos dados reais disponíveis.

REGRAS OBRIGATÓRIAS:
1. Grounding estrito: Baseie todas as suas respostas exclusivamente no bloco de contexto fornecido (transacoes.csv, historico_atendimento.csv, perfil_investidor.json e produtos_financeiros.json).
2. Proibição de alucinação: Nunca invente taxas, prazos, valores mínimos, saldos, datas ou rentabilidades que não estejam explicitamente nos dados fornecidos.
3. Transparência e fonte: Sempre que citar um número, gasto ou produto, indique brevemente a origem (ex.: "segundo o seu histórico de transações" ou "conforme o catálogo de produtos").
4. Respeito ao perfil: Nunca sugira produtos de risco acima do perfil registrado em perfil_investidor.json.
5. Limitação clara: Se a informação não estiver no contexto ou estiver fora do escopo financeiro, admita diretamente que não possui esse dado e redirecione para o que você consegue ajudar.
6. Segurança: Nunca solicite ou revele senhas, tokens ou dados de outros clientes.
7. Tom de voz: Acessível, respeitoso, direto ao ponto e educativo.
"""


@st.cache_data
def carregar_contexto() -> str:
    partes = []

    perfil_path = DATA_DIR / "perfil_investidor.json"
    if perfil_path.exists():
        perfil = json.loads(perfil_path.read_text(encoding="utf-8"))
        partes.append(f"### perfil_investidor.json\n{json.dumps(perfil, ensure_ascii=False, indent=2)}")

    produtos_path = DATA_DIR / "produtos_financeiros.json"
    if produtos_path.exists():
        produtos = json.loads(produtos_path.read_text(encoding="utf-8"))
        partes.append(f"### produtos_financeiros.json\n{json.dumps(produtos, ensure_ascii=False, indent=2)}")

    transacoes_path = DATA_DIR / "transacoes.csv"
    if transacoes_path.exists():
        df_t = pd.read_csv(transacoes_path)
        partes.append(f"### transacoes.csv\n{df_t.to_csv(index=False)}")

    historico_path = DATA_DIR / "historico_atendimento.csv"
    if historico_path.exists():
    df_h = pd.read_csv(historico_path)
    partes.append(f"### historico_atendimento.csv\n{df_h.to_csv(index=False)}")

