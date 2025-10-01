"""
https://www.acmicpc.net/problem/2493


<요구사항>

<시간복잡도>
1.5초 이내 == 150,000,000 연산

N(1 ≤ N ≤ 500,000)
탑 높이(1 ≤ h ≤ 100,000,000)

==> N^2은 택도 없다.
==> 300*N 정도?



<자연어로 풀기>
- 자기보다 키 큰 탑의 순서(index + 1) 기록
- 기록한 것을 거꾸로 출력
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())
Ts = list(map(int, rl().split()))


# START_debug:
# print("==================== start: ", Ts)
# END___debug:

answer = []
stack = []

for i, T in enumerate(Ts):
    if len(stack) == 0:
        answer.append(0)
        stack.append((i, T))
    else:
        while stack and stack[-1][1] < T:
            stack.pop()

        if len(stack) == 0:
            answer.append(0)
            stack.append((i, T))
        else:
            answer.append(stack[-1][0] + 1)
            stack.append((i, T))

print(*answer)
