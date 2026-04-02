from fastapi import FastAPI
from fastapi.responses import JSONResponse
import requests

app = FastAPI(title="CatFact API", description="Simple FastAPI Cat Facts API", version="1.0")

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to CatFact API 🐱"}

# Get random cat fact
@app.get("/api/fact")
def get_fact():
    try:
        response = requests.get("https://catfact.ninja/fact")
        data = response.json()
        return {"fact": data["fact"]}
    except Exception:
        return JSONResponse(content={"error": "Failed to fetch fact"}, status_code=500)

# Get multiple facts
@app.get("/api/facts/{count}")
def get_multiple_facts(count: int):
    facts = []
    try:
        for _ in range(count):
            response = requests.get("https://catfact.ninja/fact")
            facts.append(response.json()["fact"])
        return {"facts": facts}
    except Exception:
        return JSONResponse(content={"error": "Failed to fetch facts"}, status_code=500)

# Health check
@app.get("/health")
def health():
    return {"status": "OK"}

# Run: uvicorn app:app --reload