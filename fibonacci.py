def fib(n):
    """
    Calculate the nth Fibonacci number iteratively.
    ⚡ Bolt Optimization:
    Switched from recursive to iterative to avoid RecursionError and
    eliminate call stack memory overhead, allowing computation of large n.
    """
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
