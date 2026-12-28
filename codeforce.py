# interested drink
import sys
from bisect import bisect_right

def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))

    n = next(data)
    x = sorted(next(data) for _ in range(n))

    q = next(data)
    print("\n".join(str(bisect_right(x, next(data))) for _ in range(q)))

main()


