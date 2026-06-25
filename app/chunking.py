from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=50
)

def create_chunks(text: str):
    chunks = splitter.split_text(text)
    return chunks