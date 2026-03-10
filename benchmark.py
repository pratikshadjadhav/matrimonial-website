import time
from fibonacci import fib

def main():
    n = 1000
    print(f"Calculating fib({n})...")
    start = time.time()
    result = fib(n)
    end = time.time()
    print(f"Result (first 20 digits): {str(result)[:20]}...")
    print(f"Time taken: {end - start:.6f} seconds")

if __name__ == "__main__":
    main()
