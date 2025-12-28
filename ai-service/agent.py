from shopifyql import generate_shopifyql
from mock_data import execute_query, explain_result


def detect_intent(question: str) -> str:
    q = question.lower()

    if "stock" in q or "inventory" in q:
        return "inventory"
    if "top" in q or "selling" in q or "sales" in q:
        return "sales"
    if "customer" in q or "repeat" in q:
        return "customers"

    return "unknown"


def analyze_question(store_id: str, question: str) -> dict:
    # 1. Understand intent
    intent = detect_intent(question)

    if intent == "unknown":
        return {
            "answer": "I couldn't clearly understand the question. Please specify inventory, sales, or customers.",
            "confidence": "low"
        }

    # 2. Plan & generate ShopifyQL
    shopifyql = generate_shopifyql(intent, question)

    # 3. Execute query (mocked)
    raw_result = execute_query(intent)

    # 4. Explain result
    explanation = explain_result(intent, raw_result)

    return {
        "intent": intent,
        "shopifyql": shopifyql,
        "answer": explanation,
        "confidence": "medium"
    }