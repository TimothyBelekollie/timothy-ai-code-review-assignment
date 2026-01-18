# Write your corrected implementation for Task 1 here.
# Do not modify `task1.py`.

def calculate_average_order_value(orders):
    """
    I calculate the average order value (AOV) for non-cancelled orders.

    - I excludes orders with status 'cancelled'
    - I accepts numeric amounts and numeric strings
    - I ignores orders with invalid or non-numeric amounts
    - I returns 0 if there are no valid non-cancelled orders
    """
    total = 0.0
    valid_count = 0

    for order in orders:
        if order.get("status") == "cancelled":
            continue

        try:
            amount = float(order.get("amount"))
        except (TypeError, ValueError):
            continue

        total += amount
        valid_count += 1

    if valid_count == 0:
        return 0

    return total / valid_count