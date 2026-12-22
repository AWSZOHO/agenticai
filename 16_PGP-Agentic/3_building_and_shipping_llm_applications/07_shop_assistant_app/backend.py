# backend.py - the API. Any front end (web page, app, Streamlit) can call it.
#   GET  /health  -> {"status": "ok"}               (Docker and load balancers check this)
#   POST /ask     -> {"answer": ..., "sources": [...]}
# Run:  uvicorn backend:app --reload --port 8000     then open http://localhost:8000/docs

from fastapi import FastAPI
from pydantic import BaseModel

from shop_rag import answer

app = FastAPI(title="Shop Assistant API")


# Step 1: The shape of the request and of the response
class Question(BaseModel):
    question: str


class Answer(BaseModel):
    answer: str
    sources: list[str]


# Step 2: A health check
@app.get("/health")
def health():
    return {"status": "ok"}


# Step 3: The main endpoint
@app.post("/ask", response_model=Answer)
def ask(body: Question):
    reply, sources = answer(body.question)
    return Answer(answer=reply, sources=sources)
