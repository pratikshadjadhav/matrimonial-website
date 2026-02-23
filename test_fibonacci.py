import unittest
from fibonacci import fib

class TestFibonacci(unittest.TestCase):
    def test_small_values(self):
        self.assertEqual(fib(0), 0)
        self.assertEqual(fib(1), 1)
        self.assertEqual(fib(2), 1)
        self.assertEqual(fib(3), 2)
        self.assertEqual(fib(4), 3)
        self.assertEqual(fib(5), 5)
        self.assertEqual(fib(10), 55)

    def test_large_value_no_crash(self):
        # This should not crash with iterative implementation
        result = fib(1000)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)

    def test_very_large_value(self):
        # Test a value that definitely would have crashed recursively
        result = fib(10000)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)

if __name__ == '__main__':
    unittest.main()
