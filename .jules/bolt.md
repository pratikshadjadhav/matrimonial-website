## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).

## 2024-05-24 - Recursion Depth Limits
**Learning:** Even with memoization (O(n)), recursive solutions hit Python's default recursion depth limit (typically 1000) for large inputs.
**Action:** Prefer iterative solutions for large inputs to avoid stack overflow and remove recursion overhead, achieving O(1) space complexity.
