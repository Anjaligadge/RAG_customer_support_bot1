from langchain_groq import ChatGroq
from config import GROQ_API_KEY, GROQ_MODEL


class LLMClient:
    """
    Handles Groq LLM connection
    for response generation.
    """

    def __init__(self):
        self.llm = ChatGroq(
            groq_api_key=GROQ_API_KEY,
            model_name=GROQ_MODEL,
            temperature=0
        )

    def get_llm(self):
        """
        Return initialized LLM
        """
        return self.llm


if __name__ == "__main__":
    try:
        client = LLMClient()
        llm = client.get_llm()

        response = llm.invoke("Say hello in one sentence.")

        print("LLM Working Successfully")
        print(response.content)

    except Exception as error:
        print(f"LLM Error: {error}")