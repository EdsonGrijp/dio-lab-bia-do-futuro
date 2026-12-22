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

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

@st.cache_data
def carregar_contexto() -> str:
    partes = []
    for nome in ["perfil_investidor.json", "produtos_financeiros.json"]:
        p = DATA_DIR / nome
        if p.exists():
            partes.append(f"### {nome}\n{p.read_text(encoding='utf-8')}")
    for nome in ["transacoes.csv", "historico_atendimento.csv"]:
        p = DATA_DIR / nome
        if p.exists():
            df = pd.read_csv(p)
            partes.append(f"### {nome}\n{df.to_csv(index=False)}")
    return "\n\n".join(partes)

api_key = os.getenv("GEMINI_API_KEY", "")
with st.sidebar:
    st.header("Configuração")
    api_key_input = st.text_input("GEMINI_API_KEY", value=api_key, type="password")
    if api_key_input:
        api_key = api_key_input
    st.divider()
    for nome in ["perfil_investidor.json", "produtos_financeiros.json", "transacoes.csv", "historico_atendimento.csv"]:
        existe = (DATA_DIR / nome).exists()
        st.write(f"{'✅' if existe else '⚠️'} `{nome}`")

if not api_key:
    st.info("Cola a GEMINI_API_KEY na barra lateral para ativar o chat.")
    st.stop()

client = genai.Client(api_key=api_key)
contexto = carregar_contexto()

if "mensagens" not in st.session_state:
    st.session_state.mensagens = [{"role": "assistant", "content": "Olá! Sou o FIN. Em que posso ajudar?"}]

for m in st.session_state.mensagens:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Escreve a tua pergunta..."):
    st.session_state.mensagens.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    conteudo = f"[CONTEXTO]\n{contexto}\n\n[PERGUNTA]\n{prompt}"
    with st.chat_message("assistant"):
        try:
            resp = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=conteudo,
                config=types.GenerateContentConfig(temperature=0.2),
            )
            texto = resp.text or "Sem resposta."
        except Exception as e:
            texto = f"Erro na API: {e}"
        st.markdown(texto)
        st.session_state.mensagens.append({"role": "assistant", "content": texto})
