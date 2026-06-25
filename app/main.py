from fastapi import FastAPI

from app.schemas import ChatRequest, ChatResponse
from app.llm import ask_gemini
from app.rag import ask_rag

app = FastAPI(
    title="Basic RAG Chatbot"
)


@app.get("/")
def home():
    return {
        "message": "Basic RAG Chatbot API"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    answer, retrieved_chunks = ask_rag(request.question)

    return ChatResponse(
        answer=answer, 
        retrieved_chunks=retrieved_chunks
        )