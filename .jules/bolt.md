## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) due to redundant calculations.
**Action:** Use `functools.lru_cache` or explicit memoization for recursive functions with overlapping subproblems to reduce complexity to O(n).

## 2025-03-05 - Avoid Recursion Limits even with Memoization
**Learning:** Even when using `lru_cache` to optimize the time complexity of recursive algorithms like Fibonacci to O(n), deep recursion will still hit Python's stack limits (e.g., `RecursionError: maximum recursion depth exceeded`).
**Action:** Use an iterative approach (e.g., O(1) space, O(n) time for Fibonacci) when dealing with large sequence numbers to avoid both memory overhead from the call stack and recursion limits.
