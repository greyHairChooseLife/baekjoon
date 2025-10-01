# 정수 n개가 주어졌을 때, n개의 합을 구하는 함수를 작성하시오.
# Python 2, Python 3, PyPy, PyPy3: def solve(a: list) -> int


def solve(a: list):
    sum = 0
    for v in a:
        sum += v

    return sum
