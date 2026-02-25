import time
from fibonacci import fib

def main():
    n = 35
    print(f"Calculating fib({n})...")
    start = time.time()
    result = fib(n)
    end = time.time()
    print(f"Result: {result}")
    print(f"Time taken: {end - start:.4f} seconds")

    n_large = 1000
    print(f"\nCalculating fib({n_large})...")
    start = time.time()
    result_large = fib(n_large)
    end = time.time()
    # Don't print result because it's huge, but verify it's calculated
    print(f"Result length: {len(str(result_large))} digits")
    print(f"Time taken: {end - start:.4f} seconds")

if __name__ == "__main__":
    main()
