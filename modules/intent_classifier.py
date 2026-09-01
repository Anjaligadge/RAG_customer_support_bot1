class IntentClassifier:

    def __init__(self):
        self.escalation_keywords = [
            "fraud",
            "legal",
            "lawsuit",
            "complaint",
            "human",
            "agent",
            "emergency",
            "abuse",
            "report"
        ]

    def classify(self, query):

        query = query.lower().strip()

        if not query:
            return "general_chat"

        for keyword in self.escalation_keywords:
            if keyword in query:
                return "escalate"

        greetings = [
            "hello",
            "hi",
            "hey",
            "good morning",
            "good afternoon",
            "good evening"
        ]

        if any(greeting in query for greeting in greetings):
            return "general_chat"

        return "rag"