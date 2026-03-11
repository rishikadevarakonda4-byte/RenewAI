"""FastAPI server exposing minimal endpoints for the renewal system."""
from fastapi import FastAPI

app = FastAPI(title="RenewAI Agentic System")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "RenewAI Agentic System"}
