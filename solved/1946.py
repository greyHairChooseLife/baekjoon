"""
https://www.acmicpc.net/problem/1946
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


T = int(rl())


def doIt():
    entry_l = int(rl())
    entry = []
    for _ in range(entry_l):
        score = tuple(map(int, rl().split()))
        entry.append(score)

    entry.sort(key=lambda x: (x[0]))

    atLeast = 100_001  # left 점수에서 졌으면 이거라도 이겨야(더 낮아야)한다.
    count = 0
    for _, r in entry:
        if r < atLeast:
            atLeast = r
            count += 1

    print(count)


for _ in range(T):
    doIt()
