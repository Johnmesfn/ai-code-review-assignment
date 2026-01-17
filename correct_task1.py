def calculate_average_order_value(orders):
    if not orders:
        return 0.0

    total = 0.0
    count = 0

    for order in orders:
        if order.get("status") != "cancelled":
            try:
                total += float(order.get("amount", 0))
                count += 1
            except (TypeError, ValueError):
                continue

    return total / count if count > 0 else 0.0
