from modules.intent_classifier import IntentClassifier
from modules.retriever import Retriever
from modules.response_generator import ResponseGenerator
from modules.hitl_manager import HITLManager


class SupportWorkflow:
    def __init__(self):
        self.classifier = IntentClassifier()
        self.retriever = Retriever()
        self.generator = ResponseGenerator()
        self.hitl = HITLManager()

    def run(self, query):
        result = self.classifier.classify(query)
        intent = result["intent"]

        if intent == "escalation":
            return self.hitl.create_ticket(query)

        if intent == "general_chat":
            return "Hello! How can I help you today?"

        docs = self.retriever.get_relevant_documents(query)
        return self.generator.generate_answer(docs)