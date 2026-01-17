## Task 1 — Average Order Value

### Issues Identified
- Cancelled orders are excluded from the sum but still included in the divisor
- Division by zero occurs when all orders are cancelled or the list is empty
- No validation for missing or invalid order fields

### Corrected Behavior
The corrected implementation calculates the average order value using only non-cancelled orders with valid numeric amounts. It safely handles empty input, ignores invalid data, and avoids division by zero.

### Engineering Judgment
Reject

Reason:  
The original implementation produces incorrect results and fails under common real-world edge cases.

---

## Task 2 — Count Valid Emails

### Issues Identified
- Email validation is overly simplistic and incorrect
- Non-string values cause runtime errors
- Explanation claims safety that is not present

### Corrected Behavior
The corrected implementation performs a basic structural validation of email addresses while safely ignoring invalid and non-string inputs.

### Engineering Judgment
Request Changes

Reason:  
The core intent is reasonable, but the original implementation lacks robustness and correctness required for production usage.

---

## Task 3 — Aggregate Valid Measurements

### Issues Identified
- Invalid values are included in the divisor
- Crashes occur when values cannot be converted to floats
- Division by zero is possible
- Explanation is misleading

### Corrected Behavior
The corrected implementation averages only valid numeric measurements, safely ignores invalid entries, and handles empty or fully invalid input without errors.

### Engineering Judgment
Reject

Reason:  
The original implementation contains fundamental logical and safety flaws that lead to incorrect calculations and runtime failures.
