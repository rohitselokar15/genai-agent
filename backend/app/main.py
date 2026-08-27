from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.agent.agent import ask_agent


app = FastAPI(
    title="GenAI Agent API",
    version="1.0.0",
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "GenAI Agent API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(request: ChatRequest):

    try:
        answer = ask_agent(request.question)

        return {
            "question": request.question,
            "answer": answer,
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate response",
        )