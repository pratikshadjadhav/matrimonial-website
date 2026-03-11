## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).

## 2026-03-11 - Iteration vs Memoized Recursion Depth Limits
**Learning:** While memoized recursion (e.g., `@lru_cache`) optimizes time complexity to O(n), it still uses O(n) call stack memory and will hit Python's `RecursionError` limit for large inputs (e.g., n=1000). Iteration requires only O(1) memory and avoids function call overhead.
**Action:** Always prefer iterative solutions over memoized recursion for problems requiring large sequential depth calculations to prevent stack overflow limits and reduce constant overhead.
