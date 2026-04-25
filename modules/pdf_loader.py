from langchain_community.document_loaders import PyPDFLoader
from config import PDF_PATH


class PDFLoader:
    """
    This class is responsible for loading
    the customer support PDF knowledge base.
    """

    def __init__(self, pdf_path=PDF_PATH):
        self.pdf_path = pdf_path

    def load_pdf(self):
        """
        Load PDF and return documents.
        """
        try:
            loader = PyPDFLoader(self.pdf_path)
            documents = loader.load()

            print(f"PDF loaded successfully. Total pages: {len(documents)}")
            return documents

        except Exception as error:
            print(f"Error while loading PDF: {error}")
            return []


if __name__ == "__main__":
    pdf_loader = PDFLoader()
    docs = pdf_loader.load_pdf()

    if docs:
        print("\nFirst page preview:\n")
        print(docs[0].page_content[:1000])
