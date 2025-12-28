def execute_query(intent: str):
    if intent == "inventory":
        return {
            "Product A": 12,
            "Product B": 3
        }

    if intent == "sales":
        return {
            "Product A": 120,
            "Product B": 95,
            "Product C": 80
        }

    if intent == "customers":
        return {
            "Customer 123": 4,
            "Customer 456": 3
        }

    return {}


def explain_result(intent: str, data: dict) -> str:
    if intent == "inventory":
        low_stock = [k for k, v in data.items() if v < 5]
        return (
            f"The following products may go out of stock soon: {', '.join(low_stock)}."
            if low_stock else
            "Inventory levels look healthy for the next week."
        )

    if intent == "sales":
        top = list(data.keys())[0]
        return f"{top} is currently your best-selling product."

    if intent == "customers":
        return f"{len(data)} customers placed repeat orders in the last 90 days."

    return "No insights available."