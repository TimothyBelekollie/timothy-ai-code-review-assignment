# AI Code Review Assignment (Python)

## Candidate

- Name: Timothy Belekollie
- Approximate time spent: 60 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings

### Critical bugs

* The function divides the total value of non-cancelled orders by `len(orders)`, which includes cancelled orders, resulting in an incorrect average.
* The function can raise a `ZeroDivisionError` when the input list is empty.
* The function assumes all orders contain `"status"` and `"amount"` keys, which may lead to runtime errors with malformed data.

### Edge cases & risks

* If all orders are cancelled, the function still divides by the total number of orders instead of returning a safe default.
* Order amounts may be provided as numeric strings (e.g., `"120.50"`), which are not handled correctly in the original implementation.
* Non-numeric or missing `amount` values can silently corrupt the calculation or cause exceptions.

### Code quality / design issues

* The variable `count` is misleading because it represents the total number of orders, not the number of orders included in the calculation.
* The denominator logic is implicitly tied to input size rather than actual business logic (non-cancelled, valid orders).
* The function lacks defensive checks, reducing robustness against real-world data inconsistencies.

## 2) Proposed Fixes / Improvements

### Summary of changes

* I track the number of valid, non-cancelled orders separately from total input size.
* I safely convert order amounts to numeric values, including numeric strings.
* I skip invalid or non-numeric amounts.
* I return `0` when no valid non-cancelled orders exist to avoid division errors.

### Corrected code

See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

If I were testing this function, I would focus on:

* Empty input lists (to ensure no division errors occur).
* Inputs where all orders are cancelled.
* Orders with numeric string amounts (e.g., `"100.50"`).
* Orders with invalid or missing `amount` values.
* Mixed datasets containing valid, cancelled, and malformed orders to verify correct inclusion logic.

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation

* The explanation incorrectly states that cancelled orders are excluded from the calculation, even though they are still included in the denominator.
* It does not mention potential runtime errors such as division by zero.
* It assumes all order amounts are valid numeric values, which is not guaranteed in real-world data.

### Rewritten explanation

- This function calculates the average order value by summing the numeric amounts of all non-cancelled orders and dividing by the number of valid orders included in the calculation. Orders with status `"cancelled"` or invalid amounts are ignored. If no valid non-cancelled orders exist, the function safely returns `0`.

## 4) Final Judgment

- **Decision:** Reject
- **Justification:** The original implementation contains a critical mathematical error by using an incorrect denominator and lacks basic defensive checks, leading to incorrect results and potential runtime failures.
- **Confidence & unknowns:** I have high confidence in the corrected implementation for typical e-commerce order data. Assumes order status values and amount semantics are consistent with common conventions; additional validation rules could be added if stricter schemas are required.


---

# Task 2 — Count Valid Emails

## 1) Code Review Findings

### Critical bugs

* The function treats any value containing `"@"` as a valid email, which incorrectly classifies many invalid strings as valid.
* The function can raise a `TypeError` if the input list contains non-string values (e.g., `None`, integers).

### Edge cases & risks

* Strings such as `"@"`, `"a@"`, `"@b"`, `"a@b"`, or `"a@@b"` are incorrectly counted as valid.
* Leading or trailing whitespace is not handled.
* The function assumes all elements in the list are iterable strings.

### Code quality / design issues

* The validation logic is overly simplistic and does not align with the function’s stated purpose.
* The function name suggests semantic correctness (“valid emails”), but the implementation only checks for a single character.
* Lack of input validation reduces robustness for real-world data.

## 2) Proposed Fixes / Improvements

### Summary of changes

* I ignore non-string and empty inputs.
* I enforce exactly one `"@"` symbol.
* I require non-empty local and domain parts.
* I require a dot in the domain portion to reduce false positives.
* I keep validation intentionally lightweight and readable.

### Corrected code

See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

If I were testing this function, I would focus on:

* Empty input lists.
* Lists containing non-string values (`None`, numbers, objects).
* Common invalid formats such as `"@"`, `"a@"`, `"@b"`, `"a@b"`, `"a@@b"`.
* Valid standard emails (e.g., `"user@example.com"`).
* Emails with leading/trailing whitespace to ensure trimming is handled.

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation

* The explanation claims the function validates email addresses, but the implementation only checks for the presence of `"@"`.
* It incorrectly states that invalid entries are safely ignored, despite potential runtime errors with non-string inputs.
* The explanation overstates correctness relative to the actual logic.

### Rewritten explanation

- This function counts email strings that match a basic valid structure. It ignores non-string and empty values, requires exactly one `"@"`, ensures both local and domain parts are present, and checks that the domain contains a dot. The function returns `0` for empty input and avoids counting clearly invalid email formats.

## 4) Final Judgment

* **Decision:** Reject
* **Justification:**

  The original implementation significantly overestimates email validity and is not safe for mixed-type input. The behavior does not match the stated explanation and produces incorrect results.
* **Confidence & unknowns:**

  I have high confidence in the corrected implementation for basic validation needs. This function does not aim to fully comply with RFC email specifications, which would require more complex parsing.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings

### Critical bugs

* The function divides by `len(values)` even though it excludes `None` values from the total, producing an incorrect average.
* The function can raise a `ZeroDivisionError` when `values` is empty.
* `float(v)` can raise exceptions for non-numeric inputs, so the function is not safe for mixed-type data.

### Edge cases & risks

* If all values are `None`, the function returns `0 / len(values)` (incorrect) instead of safely returning a default value.
* Mixed input types (e.g., `"12.5"`, `"abc"`, `""`, objects) can cause runtime failures.
* The function assumes every non-None value is convertible to float, which is not guaranteed in real-world measurement data.

### Code quality / design issues

* The variable `count` is misleading because it represents total input length rather than the count of valid included measurements.
* The function lacks defensive programming and does not clearly define behavior for invalid non-None values.
* The implementation does not match the claim of “safe handling” described in the explanation.

## 2) Proposed Fixes / Improvements

### Summary of changes

* I track the number of valid measurements separately from total input size.
* I ignore `None` values.
* I safely handle non-numeric values using `try/except` during float conversion.
* I return `0` when no valid measurements exist to avoid division errors.

### Corrected code

See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

If I were testing this function, I would focus on:

* Empty input lists (to confirm no division by zero).
* Lists containing only `None`.
* Mixed valid numeric types (ints, floats, numeric strings).
* Invalid non-None values such as `"abc"`, `""`, and objects to confirm they are safely ignored.
* Typical real-world measurement lists with missing values and occasional corrupt entries to validate correctness and stability.

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation

* The code does not actually average only remaining (non-None) values because it divides by the full input length.
* The code does not “safely handle mixed input types” because `float(v)` may raise `TypeError` or `ValueError`.
* It does not ensure an accurate average due to the incorrect denominator and lack of handling for invalid values.

### Rewritten explanation

- This function computes the average of valid measurements by ignoring `None` values and attempting to convert the remaining values to floats. Values that cannot be converted are skipped. The final average is calculated using only the count of successfully included measurements. If no valid measurements are found, the function returns `0`.

## 4) Final Judgment

* **Decision:** Reject
* **Justification:**

  The original implementation contains a correctness bug (wrong denominator) and is unsafe for real-world mixed inputs, which contradicts the explanation.
* **Confidence & unknowns:**

  I have high confidence for typical measurement datasets containing numbers, numeric strings, and missing values. Behavior for “no valid measurements” is defined as returning `0`, which should be acceptable unless a different sentinel (e.g., `None`) is required by product requirements.
