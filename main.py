import streamlit as st
import json
import os

ARQUIVO = "tarefas.json"


def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []


def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)


if "tarefas" not in st.session_state:
    st.session_state.tarefas = carregar_tarefas()

st.title("Lista de Tarefas")

pendentes = sum(1 for t in st.session_state.tarefas if t["Status"] == "Pendente")
st.metric("Tarefas pendentes", pendentes)

with st.form(key="add"):
    nova = st.text_input("Nova tarefa", placeholder="Ex: Estudar Python")
    if st.form_submit_button("Adicionar"):
        if nova.strip():
            st.session_state.tarefas.append({"NomeTarefa": nova.strip(), "Status": "Pendente"})
            salvar_tarefas(st.session_state.tarefas)
            st.success("Adicionada!")
            st.rerun()
        else:
            st.warning("Digite algo válido")

st.subheader("Suas tarefas")

if not st.session_state.tarefas:
    st.info("Nenhuma tarefa ainda.")
else:
    for i, tarefa in enumerate(st.session_state.tarefas):
        col1, col2, col3 = st.columns([5, 1.5, 1.5])

        cor = "green" if tarefa["Status"] == "Concluída" else "orange"
        col1.markdown(f"**{i + 1}. {tarefa['NomeTarefa']}** – <span style='color:{cor}'>{tarefa['Status']}</span>",
                      unsafe_allow_html=True)

        if col2.button("Concluir", key=f"c_{i}", disabled=(tarefa["Status"] == "Concluída")):
            st.session_state.tarefas[i]["Status"] = "Concluída"
            salvar_tarefas(st.session_state.tarefas)
            st.rerun()

        if col3.button("Remover", key=f"r_{i}"):
            st.session_state.tarefas.pop(i)
            salvar_tarefas(st.session_state.tarefas)
            st.rerun()

if st.button("Atualizar"):
    st.rerun()