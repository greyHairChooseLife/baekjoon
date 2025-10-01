"""
https://www.acmicpc.net/problem/11866


<요구사항>
7 3
<3, 6, 2, 7, 5, 1, 4>

리스트의 길이를 초과한 idx가 다시 시작으로 돌아가 언제 멈추는지는 리스트의
길이로 나눈 나머지를 통해 얻을 수 있다.

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N, move = map(int, rl().split())

ppl = []
for n in range(1, N + 1):
    ppl.append(n)

answer = []

last_cursor = 0

while ppl:
    last_cursor = (last_cursor + move - 1) % len(ppl)
    answer.append(ppl.pop(last_cursor))

print(f"<{', '.join(map(str, answer))}>")
