from fastapi import FastAPI
from pydantic import BaseModel

from src.rag_engine import RAGEngine

app = FastAPI(title="AI RAG Study Assistant", version="1.0.0")
engine = RAGEngine(docs_path="data/docs")


class QuestionRequest(BaseModel):
    question: str
    top_k: int = 3


@app.get("/")
def home():
    return {"message": "AI RAG Study Assistant is running. Go to /docs for API testing."}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    return engine.answer(request.question, top_k=request.top_k)
