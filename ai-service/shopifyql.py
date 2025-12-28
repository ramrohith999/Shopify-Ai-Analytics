def generate_shopifyql(intent: str, question: str) -> str:
    if intent == "inventory":
        return (
            "FROM inventory_levels "
            "SHOW available "
            "GROUP BY product_title "
            "SINCE -30d"
        )

    if intent == "sales":
        return (
            "FROM orders "
            "SHOW sum(quantity) "
            "GROUP BY product_title "
            "SINCE -7d "
            "ORDER BY sum_quantity DESC "
            "LIMIT 5"
        )

    if intent == "customers":
        return (
            "FROM orders "
            "SHOW count(order_id) "
            "GROUP BY customer_id "
            "HAVING count(order_id) > 1 "
            "SINCE -90d"
        )

    return ""