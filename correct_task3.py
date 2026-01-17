def average_valid_measurements(values):
    if not values:
        return 0.0

    total = 0.0
    count = 0

    for v in values:
        if v is None:
            continue
        try:
            total += float(v)
            count += 1
        except (TypeError, ValueError):
            continue

    return total / count if count > 0 else 0.0
