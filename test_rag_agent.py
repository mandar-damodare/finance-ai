from agents.rag_agent import RAGAgent

rag = RAGAgent()

text = rag.query_pdf(
    "temp_report.pdf",
    "What is target price?"
)

print(text)