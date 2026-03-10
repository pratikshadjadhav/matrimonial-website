## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).

## 2024-05-23 - Iterative vs Recursive with Memoization
**Learning:** While memoization (e.g., `lru_cache`) optimizes recursive functions by avoiding redundant subproblem calculations (O(n) time), it still suffers from O(n) space complexity and is bound by Python's recursion depth limit (which fails on n=1000).
**Action:** Always favor a bottom-up iterative approach for simple dynamic programming problems (like Fibonacci) to achieve O(1) space complexity and avoid recursion limit errors entirely.
