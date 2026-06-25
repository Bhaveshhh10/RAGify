from app.document_loader import load_document
from app.chunking import create_chunks
from app.vector_store import store_chunks

text = load_document("data/knowledge.txt")

chunks = create_chunks(text)

store_chunks(chunks)

print("Knowledge Base Created Successfully!")