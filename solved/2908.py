# 정수 n개가 주어졌을 때, n개의 합을 구하는 함수를 작성하시오.
# Python 2, Python 3, PyPy, PyPy3: def solve(a: list) -> int

import sys

a, b = sys.stdin.readline().split()

aa = int(a[::-1])
bb = int(b[::-1])

if aa > bb:
    print(aa)
else:
    print(bb)
