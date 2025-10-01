"""
https://www.acmicpc.net/problem/2748
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


n = int(rl())

if n <= 1:
    print(n)
    sys.exit()


# bottom_up
def fibo(n, cache: list):
    cache.extend([False] * (n))

    for i in range(2, n + 1):
        cache[i] = cache[i - 1] + cache[i - 2]

    return cache[n]


print(fibo(n, [0, 1]))
