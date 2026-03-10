# Optimization: Iterative approach prevents RecursionError on large values of n
# and reduces space complexity from O(n) to O(1) compared to recursive memoization.
def fib(n):
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
