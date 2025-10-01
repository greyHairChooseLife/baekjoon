"""
https://www.acmicpc.net/problem/9935


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


STR = rl()
bomb = rl()

# START_debug:
# print(STR, bomb, sep="\n")
# print("==============================\n")
# END___debug:

# arr[:idx+1] # 이거 idx 늘려가면서 찾아. +1은 다음자리까지 가능해야하니까

ans = []
for C in STR:
    ans.append(C)

    if C == bomb[-1]:
        if "".join(ans[-len(bomb) :]) == bomb:
            for _ in range(len(bomb)):
                ans.pop()

print("".join(ans) if ans else "FRULA")
