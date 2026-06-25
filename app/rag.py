from app.vector_store import search_chunks
from app.llm import ask_gemini


def ask_rag(question: str):
    """
    Complete RAG Pipeline
    """

    results = search_chunks(question)

    retrieved_chunks = results["documents"][0]

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not available in the context,
say "I don't have enough information."

Context:
{context}

Question:
{question}

Answer:
"""

    answer = ask_gemini(prompt)

    return answer, retrieved_chunks