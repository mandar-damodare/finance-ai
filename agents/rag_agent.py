from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from pypdf import PdfReader


class RAGAgent:

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def read_pdf(self, file_path):
        text = ""

        reader = PdfReader(file_path)

        for page in reader.pages:
            t = page.extract_text()
            if t:
                text += t + "\n"

        return text

    def build_vectorstore(self, file_path):

        text = self.read_pdf(file_path)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150
        )

        docs = splitter.create_documents([text])

        db = FAISS.from_documents(docs, self.embeddings)

        return db

    def query_pdf(self, file_path, question):

        db = self.build_vectorstore(file_path)

        docs = db.similarity_search(question, k=4)

        return "\n\n".join([d.page_content for d in docs])