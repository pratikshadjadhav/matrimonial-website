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

if __name__ == "__main__":
    main()
