from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    """
    Calculates the nth Fibonacci number iteratively.
    Time Complexity: O(n)
    Space Complexity: O(1) (excluding result size)
    """
    if n < 0:
        raise ValueError("Input must be non-negative")
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
