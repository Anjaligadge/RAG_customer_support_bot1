import streamlit as st
from modules.pdf_loader import PDFLoader
from modules.text_splitter import TextSplitter
from modules.vector_store import VectorStore
from modules.retriever import Retriever
from modules.intent_classifier import IntentClassifier
from modules.response_generator import ResponseGenerator
from modules.hitl_manager import HITLManager


st.set_page_config(
    page_title="RAG Customer Support Assistant",
    page_icon="🤖",
    layout="centered"
)


# ---------- TITLE ----------
st.markdown(
    """
    <h1 style='text-align: center;'>🤖 RAG Customer Support Assistant</h1>
    <p style='text-align: center;'>AI-powered semantic customer support system</p>
    <hr>
    """,
    unsafe_allow_html=True
)


# ---------- SESSION HISTORY ----------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------- LOAD VECTOR DB ----------
@st.cache_resource

def initialize_system():
    pdf_loader = PDFLoader("data/company_policy.pdf")
    documents = pdf_loader.load_pdf()

    splitter = TextSplitter()
    chunks = splitter.split_documents(documents)

    vector_store = VectorStore()
    db = vector_store.create_vector_store(chunks)

    retriever = Retriever(db)

    return retriever


retriever = initialize_system()
intent_classifier = IntentClassifier()
response_generator = ResponseGenerator()
hitl_manager = HITLManager()


# ---------- INPUT ----------
query = st.chat_input("Ask your question...")


# ---------- PROCESS QUERY ----------
if query:

    st.session_state.chat_history.append({
        "role": "user",
        "message": query
    })

    intent = intent_classifier.classify(query)

    if intent == "escalate":

        ticket_id = hitl_manager.escalate_issue(query)

        response = f" Your issue has been escalated to a human support agent. Ticket ID: {ticket_id}"

    else:

        docs = retriever.retrieve(query)

        context = "\n".join([doc.page_content for doc in docs])

        response = response_generator.generate_response(query, context)

    st.session_state.chat_history.append({
        "role": "assistant",
        "message": response
    })


# ---------- DISPLAY CHAT ----------
for chat in st.session_state.chat_history:

    if chat["role"] == "user":
        with st.chat_message("user"):
            st.markdown(chat["message"])

    else:
        with st.chat_message("assistant"):
            st.markdown(chat["message"])


# ---------- SIDEBAR ----------
with st.sidebar:

    st.header(" Project Info")

    st.write("""
    Technologies Used:

    - LangChain
    - ChromaDB
    - HuggingFace Embeddings
    - Streamlit
    - LangGraph
    - RAG Pipeline
    - Semantic Search
    """)

    st.success("System Running Successfully")