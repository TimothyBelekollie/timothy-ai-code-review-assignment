# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.

def average_valid_measurements(values):
    """
   I Compute the average of valid measurements.

    - I ignores None values
    - I ignores values that cannot be converted to float
    - I returns 0 if no valid measurements exist
    """
    total = 0.0
    valid_count = 0

    for v in values:
        if v is None:
            continue

        try:
            total += float(v)
        except (TypeError, ValueError):
            continue

        valid_count += 1

    if valid_count == 0:
        return 0

    return total / valid_count