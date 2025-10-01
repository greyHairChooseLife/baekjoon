# 정수 n개가 주어졌을 때, n개의 합을 구하는 함수를 작성하시오.
# Python 2, Python 3, PyPy, PyPy3: def solve(a: list) -> int

# import sys

# a, b, c = map(int, sys.stdin.readline().split())

# day = 0
# moved = 0

# while True:
#     day += 1
#     moved += a
#     if moved >= c:
#         break
#     moved -= b

# print(day)

import math
import sys

a, b, c = map(int, sys.stdin.readline().split())

하루에_올라가는_거리 = a - b
마지막_한_발자국_까지_거리 = c - a

day = math.ceil(마지막_한_발자국_까지_거리 / 하루에_올라가는_거리) + 1

print(day)
