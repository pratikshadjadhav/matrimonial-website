## 2024-05-23 - Optimizing Recursive Fibonacci
**Learning:** Recursion without memoization leads to exponential time complexity (O(2^n)) and hits recursion depth limits (RecursionError) for large inputs.
**Action:** Replace recursion with an iterative loop. This avoids the recursion limit entirely and reduces space complexity to O(1) while maintaining O(n) time complexity.
