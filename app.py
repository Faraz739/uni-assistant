import streamlit as st

import config
from llm import generate_answer
from rag import search

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Ask about university policies.")


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            st.caption("Source: " + (", ".join(message["sources"]) or "none"))


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question", max_chars=500)

if question:
    user_message = {"role": "user", "content": question}
    st.session_state.messages.append(user_message)
    show(user_message)

    try:
        with st.spinner("Searching the documents..."):
            chunks = search(question)
            answer = generate_answer(question, chunks) if chunks else config.NOT_FOUND
    except Exception as error:
        print("Error:", error)  # visible in the Streamlit Cloud logs
        st.error("Something went wrong. Please try again in a moment.")
    else:
        sources = []
        if config.NOT_FOUND.lower() in answer.lower().replace("’", "'"):
            answer = config.NOT_FOUND
        else:
            sources = sorted({c["source"] for c in chunks})
        reply = {"role": "assistant", "content": answer, "sources": sources}
        st.session_state.messages.append(reply)
        show(reply)
