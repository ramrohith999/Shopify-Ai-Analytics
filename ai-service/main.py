from fastapi import FastAPI
from agent import analyze_question

app = FastAPI(title="Shopify AI Analytics Agent")


@app.post("/analyze")
def analyze(payload: dict):
    store_id = payload.get("store_id")
    question = payload.get("question")

    if not store_id or not question:
        return {
            "error": "store_id and question are required"
        }

    return analyze_question(store_id, question)