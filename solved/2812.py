"""
https://www.acmicpc.net/problem/2812


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N, K = [int(x) for x in rl().split()]
num_str = rl()

stack = []
remove_count = 0

for digit in num_str:
    # 스택이 비어있지 않고, 마지막 숫자가 현재 숫자보다 작고, 아직 K개를 다 제거하지 않았다면
    while stack and remove_count < K and stack[-1] < digit:
        stack.pop()
        remove_count += 1
    stack.append(digit)

# 만약 K개를 다 제거하지 못했다면, 뒤에서 남은 만큼 제거
result = stack[: N - K]

print("".join(result))
