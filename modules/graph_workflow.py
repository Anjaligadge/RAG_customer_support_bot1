from modules.intent_classifier import IntentClassifier
from modules.retriever import Retriever
from modules.response_generator import ResponseGenerator
from modules.hitl_manager import HITLManager
from modules.vector_store import VectorStore


class SupportWorkflow:

    def __init__(self):
        self.classifier = IntentClassifier()

        vector_store = VectorStore()
        db = vector_store.load_vector_store()

        self.retriever = Retriever(db)
        self.generator = ResponseGenerator()
        self.hitl = HITLManager()

    def run(self, query):

        intent = self.classifier.classify(query)

        if intent == "escalate":
            return self.hitl.create_ticket(query)

        if intent == "general_chat":
            return "Hello! How can I help you today?"

        docs = self.retriever.retrieve(query)

        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        return self.generator.generate_response(query, context)