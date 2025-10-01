"""
https://www.acmicpc.net/problem/1931
회의 최대 개수
시작/종료 시간이 겹치지 않아야
시작/종료를 겹치기 가능
시작/종료시간이 같은 경우도 있음

이중반복은 안돼
다른 회의를 품을 수 있는 애들은 다 제껴

어쨌든 빨리 끝나면 장땡
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())

entry = []
for _ in range(N):
    (start, end) = map(int, rl().split())
    entry.append((start, end))

entry.sort(key=lambda x: (x[1], x[0]))
count = 1
latest = entry[0]

for i in range(1, N):
    if entry[i][0] >= latest[1]:
        latest = entry[i]
        count += 1
        # print("ho!:", entry[i])

print(count)
