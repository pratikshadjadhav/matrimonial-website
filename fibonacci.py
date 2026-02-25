from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    """
    Calculates the nth Fibonacci number iteratively.
    Optimized from recursive to iterative to avoid recursion depth limits.
    """
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
