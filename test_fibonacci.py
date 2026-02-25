import unittest
from fibonacci import fib
import sys

# Increase recursion limit slightly for test runner itself if needed,
# but we want to test that fib fails with default limit (or passes after optimization).
# Actually, we should not touch sys.setrecursionlimit because we want to prove it fails without it.

class TestFibonacci(unittest.TestCase):
    def test_fib_small(self):
        self.assertEqual(fib(0), 0)
        self.assertEqual(fib(1), 1)
        self.assertEqual(fib(2), 1)
        self.assertEqual(fib(3), 2)
        self.assertEqual(fib(5), 5)

    def test_fib_35(self):
        self.assertEqual(fib(35), 9227465)

    def test_fib_large(self):
        # This is expected to fail with the current recursive implementation
        # But should pass after optimization
        result = fib(2000)
        self.assertTrue(result > 0)

    def test_negative_input(self):
        # We will test negative input behavior once we implement it.
        # For now, let's just leave it passing or test it if we decide to handle it.
        # But let's verify fib(-1)
        # Original implementation: fib(-1) returns -1.
        self.assertEqual(fib(-1), -1)

if __name__ == '__main__':
    unittest.main()
