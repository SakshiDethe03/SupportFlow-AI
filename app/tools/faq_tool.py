from langchain.tools import tool

from app.rag.retriever import retriever


@tool
def search_faq(question: str):
    """
    Search the FAQ knowledge base for information related to a customer question.
    """

    docs = retriever.invoke(question)

    if not docs:
        return "No relevant FAQ information found."

    return docs[0].page_content
