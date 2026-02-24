## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).
## 2024-05-23 - Recursion Limit Bottleneck
**Learning:** Python's default recursion limit (usually 1000) prevents calculating large recursive sequences even with memoization.
**Action:** Use iterative approaches for algorithms that may exceed the recursion depth, ensuring O(n) time and O(1) space complexity without stack overflow risk.
