import time
from fibonacci import fib

def main():
    n = 2000
    print(f"Calculating fib({n})...")
    start = time.time()
    result = fib(n)
    end = time.time()
    print(f"Result length: {len(str(result))} digits")
    print(f"Time taken: {end - start:.6f} seconds")

    n = 10000
    print(f"Calculating fib({n})...")
    start = time.time()
    result = fib(n)
    end = time.time()
    print(f"Result length: {len(str(result))} digits")
    print(f"Time taken: {end - start:.6f} seconds")

if __name__ == "__main__":
    main()
