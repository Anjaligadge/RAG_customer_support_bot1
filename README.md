# RAG-Based Customer Support Assistant

A production-ready AI customer support system built using LangGraph, ChromaDB, Groq LLM, and Human-in-the-Loop (HITL) escalation.

This project processes a PDF knowledge base, retrieves relevant information using embeddings, answers customer queries contextually, routes queries based on intent, and escalates sensitive or complex issues to a human support agent when required.

This system was designed as part of a RAG Internship Project focused on system design thinking, workflow orchestration, and applied implementation of Retrieval-Augmented Generation (RAG).

---

## Project Objective

The main goal of this project is to design and implement a scalable AI-powered customer support assistant that:

* Loads and processes PDF knowledge base documents
* Splits documents into meaningful chunks
* Stores embeddings in ChromaDB
* Retrieves relevant information using semantic search
* Uses LangGraph for workflow orchestration
* Routes responses based on user intent
* Supports Human-in-the-Loop (HITL) escalation

---

## Features

* PDF Knowledge Base Support
* Semantic Search using ChromaDB
* Retrieval-Augmented Generation (RAG)
* Intent Classification and Query Routing
* LangGraph Workflow Engine
* Human-in-the-Loop (HITL) Escalation
* Groq LLM Integration (Free Tier)
* Streamlit-based User Interface
* CLI-based Testing Support
* Scalable Modular Folder Structure

---

## Architecture Diagram

```text
User Query
    │
    ▼
┌─────────────────────┐
│   User Interface    │
│ (CLI / Streamlit)   │
└──────────┬──────────┘
           │
           ▼
┌────────────────────────────┐
│   LangGraph Workflow       │
│   Input → Process → Output │
└──────────┬─────────────────┘
           │
           ▼
┌─────────────────────┐
│ Intent Classifier   │
│ Detect Query Type   │
└──────────┬──────────┘
           │
   ┌───────┼────────┐
   ▼       ▼        ▼
┌──────┐ ┌──────┐ ┌──────┐
│ RAG  │ │Direct│ │HITL  │
│ Node │ │ Node │ │ Node │
└──┬───┘ └──┬───┘ └──┬───┘
   └────────┴────────┘
            │
            ▼
┌─────────────────────┐
│   Output Node       │
│ Final Response      │
└─────────────────────┘
```

---

## Routing Logic

| Intent         | Condition                      | Route       |
| -------------- | ------------------------------ | ----------- |
| document_query | High confidence                | RAG Node    |
| general_chat   | Greeting / normal conversation | Direct Node |
| out_of_scope   | Unrelated question             | Direct Node |
| escalation     | Legal / fraud / complaint      | HITL Node   |
| any            | Confidence < threshold         | HITL Node   |

---

## Project Structure

```text
RAG_customer_support_bot/
│
├── data/
│   └── company_policy.pdf
│
├── modules/
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── intent_classifier.py
│   ├── graph_workflow.py
│   ├── hitl_manager.py
│   ├── llm_client.py
│   └── response_generator.py
│
├── app.py
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── RAG_HLD_Document.docx
├── RAG_LLD_Document.docx
├── Technical_Documentation.docx
│
└── escalation_log.json
```

---

## Technologies Used

* Python
* LangChain
* LangGraph
* ChromaDB
* Groq API
* Streamlit
* PyPDF
* HuggingFace Embeddings
* RecursiveCharacterTextSplitter

---

## Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/Anjali-Gadge/RAG_customer_support_bot.git
cd RAG_customer_support_bot
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Add Groq API Key

Create a `.env` file and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### Step 4: Add Your PDF File

Place your real PDF file inside:

```text
data/company_policy.pdf
```

Example:

* Refund policy
* FAQ document
* Customer support manual
* Company policy document

---

## Run the Project

### Build Vector Store

```bash
python main.py
```

Choose:

```text
1. Build Vector Store
```

This will:

* Load PDF
* Split into chunks
* Create embeddings
* Store vectors in ChromaDB

### Start Chat

Run again:

```bash
python main.py
```

Choose:

```text
2. Start Chat
```

### Streamlit UI (Optional)

```bash
streamlit run app.py
```

---

## Example Queries

### RAG Query

```text
What is the refund policy?
```

### General Chat

```text
Hello, how are you?
```

### HITL Escalation

```text
My account was hacked and I want to talk to a manager
```

---

## Module Description

### pdf_loader.py

Loads PDF knowledge base using PyPDFLoader.

### text_splitter.py

Splits loaded documents into smaller overlapping chunks.

### vector_store.py

Creates and manages ChromaDB vector database.

### retriever.py

Retrieves top relevant chunks using similarity search.

### intent_classifier.py

Classifies user query intent for routing.

### graph_workflow.py

Defines LangGraph workflow nodes and execution path.

### hitl_manager.py

Handles Human-in-the-Loop escalation and ticket creation.

### llm_client.py

Connects Groq LLM for response generation.

### response_generator.py

Formats final answer returned to the user.

---

## Future Enhancements

* Multi-document support
* FastAPI deployment
* Real human support integration
* Feedback learning system
* Memory-based conversations
* Admin dashboard for escalations
* Docker deployment

---

## Author

Anjali Gadge
Artificial Intelligence and Machine Learning Engineer

---

## License

This project is created for educational and internship submission purposes.
