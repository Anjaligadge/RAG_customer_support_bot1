from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from config import VECTOR_DB_PATH


class VectorStoreManager:
    def __init__(self):
        self.embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def create_vector_store(self, chunks):
        db = Chroma.from_documents(
            documents=chunks,
            embedding=self.embedding_model,
            persist_directory=VECTOR_DB_PATH
        )
        db.persist()
        print("Vector store created successfully")
        return db

    def load_vector_store(self):
        return Chroma(
            persist_directory=VECTOR_DB_PATH,
            embedding_function=self.embedding_model
        )