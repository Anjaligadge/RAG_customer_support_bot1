import os
from dotenv import load_dotenv

load_dotenv()

# Groq API
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.1-8b-instant"

# PDF Path
PDF_PATH = "data/company_policy.pdf"

# Vector Database
VECTOR_DB_PATH = "vectorstore"

# Chunk Settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K_RETRIEVAL = 3

# HITL
HITL_CONFIDENCE_THRESHOLD = 0.60

HITL_ESCALATION_KEYWORDS = [
    "refund",
    "complaint",
    "lawsuit",
    "legal",
    "fraud",
    "account hacked",
    "data breach",
    "manager",
    "supervisor",
    "talk to human",
    "speak to agent"
]
