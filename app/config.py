import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini Model
MODEL_NAME = "gemini-2.5-flash"

# ChromaDB storage path
CHROMA_DB_PATH = "chroma_db"

# Default chunk size
CHUNK_SIZE = 500

# Overlap between chunks
CHUNK_OVERLAP = 100