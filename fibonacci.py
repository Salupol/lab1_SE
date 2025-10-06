# Fibonacci numbers - iterative + fast doubling for large n
# Usage: python3 fibonacci.py N
import sys

def fib_fast_doubling(n):
    # returns (F(n), F(n+1))
    if n == 0:
        return (0, 1)
    a, b = fib_fast_doubling(n >> 1)
    c = a * ((b << 1) - a)
    d = a * a + b * b
    if n & 1:
        return (d, c + d)
    else:
        return (c, d)

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 fibonacci.py N")
        sys.exit(1)
    try:
        n = int(sys.argv[1])
    except ValueError:
        print("N must be an integer")
        sys.exit(1)
    if n < 0:
        print("N must be non-negative")
        sys.exit(1)
    fn, _ = fib_fast_doubling(n)
    print(fn)

if __name__ == "__main__":
    main()
