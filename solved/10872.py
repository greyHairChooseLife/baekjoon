"""
https://www.acmicpc.net/problem/10872
0보다 크거나 같은 정수 N이 주어진다. 이때, N!을 출력하는 프로그램을 작성하시오.
n! = (n) * (n-1) * ... * 1
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())


def cal(n):
    if n > 1:
        return n * cal(n - 1)
    else:
        return 1


print(cal(N))
