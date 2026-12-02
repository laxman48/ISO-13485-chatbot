import streamlit as st
from qa import ask_question

st.set_page_config(
    page_title="ISO 13485 Chatbot",
    page_icon="🏥"
)

st.title("🏥 ISO 13485 Chatbot")

question = st.text_input(
    "Ask ISO 13485 Question"
)

if st.button("Submit"):

    if question:

        answer = ask_question(question)

        st.write("### Answer")
        st.write(answer)