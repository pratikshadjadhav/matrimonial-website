import time
from fibonacci import fib

def main():
    n = 10000
    print(f"Calculating fib({n})...")
    start = time.time()
    result = fib(n)
    end = time.time()
    # We only print the length of result for very large numbers to keep output clean
    print(f"Result length: {len(str(result))} digits")
    print(f"Time taken: {end - start:.6f} seconds")

if __name__ == "__main__":
    main()
