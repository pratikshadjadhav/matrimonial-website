## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).

## 2026-02-23 - Recursion Limit vs Memoization
**Learning:** Python's recursion limit (default 1000) causes crashes for large inputs even with `lru_cache`. Memoization optimizes time complexity but does not solve stack depth issues.
**Action:** Prefer iterative implementations for algorithms that may require deep recursion (e.g., n > 1000), or increase recursion limit if iteration is not feasible.
