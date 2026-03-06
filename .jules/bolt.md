## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).

## 2026-03-06 - Python Recursion Limit vs O(1) Iterative Approach
**Learning:** Even with `@lru_cache` preventing exponential time, recursive functions in Python remain bottlenecked by the call stack and hard limits (default 1000). For simple DP/recurrence problems like Fibonacci, the function call overhead dominates the operation.
**Action:** Default to iterative loops storing the last N values (O(1) space) when encountering straightforward linear recurrences, bypassing recursion depth limits entirely.
