"""ROL 1 · Interfaz. Arrancar con:  streamlit run app.py"""
import streamlit as st

import historial
from costes import coste
from llm import MODELO, MODO_PRUEBA, responder
from prompts import prompt_sistema

st.set_page_config(page_title="AI Challenge", page_icon="🤖")
st.title("Nuestro asistente")          # IDEA: nombre y estilo del equipo
st.caption("Modo prueba (sin clave)" if MODO_PRUEBA else f"Conectado a {MODELO}")

if "historial" not in st.session_state:
    st.session_state.historial = []
    st.session_state.gasto = 0.0

with st.sidebar:
    st.metric("Gasto de esta sesión", f"{st.session_state.gasto:.4f} $")
    if st.button("Guardar conversación") and st.session_state.historial:
        st.success(f"Guardada en {historial.guardar(st.session_state.historial).name}")

for m in st.session_state.historial:
    with st.chat_message(m["role"]):
        st.write(m["content"])

pregunta = st.chat_input("Escribe aquí")
if pregunta:
    st.session_state.historial.append({"role": "user", "content": pregunta})
    with st.chat_message("user"):
        st.write(pregunta)
    texto, t_in, t_out = responder(st.session_state.historial, prompt_sistema())
    st.session_state.gasto += coste(t_in, t_out)
    st.session_state.historial.append({"role": "assistant", "content": texto})
    with st.chat_message("assistant"):
        st.write(texto)
