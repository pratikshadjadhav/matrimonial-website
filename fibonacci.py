def fib(n):
    """
    Calculates the nth Fibonacci number iteratively.

    Optimization:
    - Replaced recursive implementation with an iterative loop.
    - Avoids RecursionError for large n (e.g., n > 1000).
    - Reduces Space Complexity from O(n) (stack depth) to O(1).
    - Maintains Time Complexity at O(n).
    """
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
