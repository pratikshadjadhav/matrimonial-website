def fib(n):
    # Performance Optimization:
    # Switched from recursive with @lru_cache to iterative approach.
    # While @lru_cache avoids O(2^n) time complexity, recursion is still limited
    # by Python's max recursion depth (default 1000) leading to RecursionError.
    # The iterative approach achieves O(n) time and O(1) space, avoiding recursion
    # depth limits entirely and bypassing function call overheads.
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
