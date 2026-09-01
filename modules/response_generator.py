from modules.llm_client import LLMClient


class ResponseGenerator:

    def __init__(self):
        self.llm = LLMClient()

    def generate_response(self, query, context):

        prompt = f"""
You are a professional customer support assistant.

Use the provided context to answer the question accurately.

Context:
{context}

Question:
{query}

Answer:
"""

        response = self.llm.generate(prompt)

        return response