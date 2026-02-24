import unittest
from fibonacci import fib

class TestFibonacci(unittest.TestCase):
    def test_small_inputs(self):
        self.assertEqual(fib(0), 0)
        self.assertEqual(fib(1), 1)
        self.assertEqual(fib(2), 1)
        self.assertEqual(fib(5), 5)
        self.assertEqual(fib(10), 55)

    def test_large_input(self):
        # This will fail with recursion depth limit on current implementation
        result = fib(2000)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)

if __name__ == '__main__':
    unittest.main()
