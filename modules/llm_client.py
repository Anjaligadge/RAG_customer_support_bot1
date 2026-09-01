from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from config import GROQ_API_KEY, GROQ_MODEL


class LLMClient:

    def __init__(self):
        self.llm = ChatGroq(
            groq_api_key=GROQ_API_KEY,
            model_name=GROQ_MODEL
        )

    def generate(self, prompt):
        response = self.llm.invoke([
            HumanMessage(content=prompt)
        ])

        return response.content