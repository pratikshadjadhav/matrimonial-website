def fib(n):
    """
    Calculate the nth Fibonacci number iteratively.

    This implementation avoids recursion depth limits and stack overflow issues
    associated with recursive solutions for large inputs.
    It has O(n) time complexity and O(1) space complexity.
    """
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
