class Retriever:

    def __init__(self, db):
        self.db = db

    def retrieve(self, query):

        docs = self.db.similarity_search(query, k=3)

        return docs
