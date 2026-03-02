from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from rag_service import ask
app = FastAPI(title="Mental Health RAG API")

class QuestionRequest(BaseModel):
    question: str

class QuestionResponse(BaseModel):
    answer: str
    sources: list
@app.get("/ask", response_model=QuestionResponse)
def root():
    return {"message": "Welcome to the Mental Health RAG API. Use the /ask endpoint to ask questions."}
@app.post("/ask", response_model=QuestionResponse)
def ask_question(request: QuestionRequest):
    try:
        answer, sources = ask(request.question)
        return QuestionResponse(answer=answer, sources=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    