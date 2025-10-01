"""
https://www.acmicpc.net/problem/1541
최소값으로 만든다 => 음수를 최대한 키운다.
1. '-' 기호가 나오면 그다음 + 나오기 전까지 묶어
2. 반복
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


def remove_prefix(str: str):
    return str.lstrip("0") or "0"


arr = rl().split("-")

plus = arr[:1:]
# plus = list(map(int, plus))
plus = list(map(lambda x: list(map(remove_prefix, x.split("+"))), plus))
plus = list(map(eval, map(lambda x: "+".join(x), plus)))

minus = arr[1::]
minus = list(map(lambda x: list(map(remove_prefix, x.split("+"))), minus))
minus = list(map(eval, map(lambda x: "+".join(x), minus)))

print(plus[0] - sum(minus))

# expression = list(map(lambda x: x.lstrip("0") or "0", rl().split("-")))
# print(eval("-".join([str(eval(x)) for x in expression])))
