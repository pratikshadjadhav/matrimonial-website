## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).

## 2024-05-23 - Recursion Depth Limit
**Learning:** Recursive functions, even with memoization, can hit the recursion depth limit for large inputs (e.g., n=2000).
**Action:** Replace recursive implementation with iterative loop to handle large inputs and avoid `RecursionError`.
