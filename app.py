import streamlit as st
from modules.graph_workflow import SupportWorkflow

st.title("RAG Customer Support Assistant")

bot = SupportWorkflow()

query = st.text_input("Ask your question")

if st.button("Submit"):
    if query:
        response = bot.run(query)
        st.write(response)