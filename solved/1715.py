"""
https://www.acmicpc.net/problem/1715


<요구사항>

<시간복잡도>
1초 == 1_0000_0000 연산
(N < 10,000 이어야 N^2 가능)

==>


<자연어로 풀기>

- 최소힙으로 전부 넣어
- 하나 남을때까지 반복
    - 두개 빼
    - 합쳐서 다시 넣어
"""

import heapq
import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())
cards = [int(rl()) for _ in range(N)]


# START_debug:
# print(cards)
# END___debug:

heap = []

for card in cards:
    heapq.heappush(heap, card)

accum = 0

while len(heap) > 1:
    cost = heapq.heappop(heap) + heapq.heappop(heap)
    accum += cost
    heapq.heappush(heap, cost)

print(accum)
