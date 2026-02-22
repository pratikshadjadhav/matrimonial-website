## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).
