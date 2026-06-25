from sentence_transformers import SentenceTransformer # to convert text to embedding vectors

# Load the embedding model once
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def get_embedding(text: str):
    """
    Converts text into an embedding vector.
    """
    embedding = embedding_model.encode(text)

    return embedding