from config import TOP_K_RETRIEVAL
from modules.vector_store import VectorStoreManager


class Retriever:
    def __init__(self):
        self.db = VectorStoreManager().load_vector_store()

    def get_relevant_documents(self, query):
        results = self.db.similarity_search(query, k=TOP_K_RETRIEVAL)
        return results
