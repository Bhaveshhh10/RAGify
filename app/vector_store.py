import chromadb

from app.config import CHROMA_DB_PATH

# Create a persistent Chroma client
client = chromadb.PersistentClient(path=CHROMA_DB_PATH)# to save even after the program ends, we use PersistentClient instead of Client 

# Create (or get) a collection
collection = client.get_or_create_collection(
    name="knowledge_base"
)

from app.embeddings import get_embedding


def store_chunks(chunks):
    """
    Stores chunks and their embeddings in ChromaDB.
    """

    for index, chunk in enumerate(chunks):

        embedding = get_embedding(chunk)

        collection.add(
            ids=[str(index)],
            documents=[chunk],
            embeddings=[embedding.tolist()]
        )

def show_database():

    data = collection.get()

    print("\n========== CHROMADB ==========\n")

    for doc_id, document in zip(
        data["ids"],
        data["documents"]
    ):

        print(f"ID : {doc_id}")

        print(document)

        print("-"*50)

def search_chunks(query: str, n_results: int = 3):
    """
    Searches ChromaDB for the most relevant chunks.
    """

    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=n_results
    )

    return results