from app.document_loader import load_document
from app.chunking import create_chunks
from app.vector_store import store_chunks
from app.rag import ask_rag

# Index the document
text = load_document("data/knowledge.txt")
chunks = create_chunks(text)
store_chunks(chunks)

print("=" * 60)

question = input("Ask something: ")

answer = ask_rag(question)

print("\n")

print("=" * 60)

print(answer)

print("=" * 60)