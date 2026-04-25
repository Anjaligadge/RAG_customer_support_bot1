class ResponseGenerator:
    def generate_answer(self, docs):
        if not docs:
            return "Sorry, I could not find relevant information."

        answer = "\n\n".join([doc.page_content for doc in docs[:2]])
        return answer