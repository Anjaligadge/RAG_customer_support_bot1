from config import HITL_ESCALATION_KEYWORDS


class IntentClassifier:
    def classify(self, query):
        query = query.lower()

        for word in HITL_ESCALATION_KEYWORDS:
            if word in query:
                return {
                    "intent": "escalation",
                    "confidence": 0.95
                }

        if any(x in query for x in ["hi", "hello", "hey"]):
            return {
                "intent": "general_chat",
                "confidence": 0.90
            }

        return {
            "intent": "document_query",
            "confidence": 0.75
        }