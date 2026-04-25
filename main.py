from modules.pdf_loader import PDFLoader
from modules.text_splitter import TextSplitter
from modules.vector_store import VectorStoreManager
from modules.graph_workflow import SupportWorkflow


def build_vector_store():
    loader = PDFLoader()
    documents = loader.load_pdf()

    splitter = TextSplitter()
    chunks = splitter.split_documents(documents)

    VectorStoreManager().create_vector_store(chunks)


if __name__ == "__main__":
    print("1. Build Vector Store")
    print("2. Start Chat")

    choice = input("Enter choice: ")

    if choice == "1":
        build_vector_store()

    elif choice == "2":
        bot = SupportWorkflow()

        while True:
            query = input("\nAsk your question: ")

            if query.lower() == "exit":
                break

            response = bot.run(query)
            print("\nResponse:")
            print(response)