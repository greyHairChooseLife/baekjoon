"""
https://www.acmicpc.net/problem/11279


<요구사항>
자연수 -> 넣어라
0 -> 가장 큰 값 제거 및 출력(만약 비어있는 경우 0을 출력)

<입력>
N(1 ≤ N ≤ 100,000)

<자연어로 풀기>
넣을 때마다 자기보다 작은거 찾아서 그 오른쪽에 넣기
출력할 땐 맨 우측이랑만 비교하기

==> 시간복잡도 때문에 실패, O(n)이하 방법을 써야한다.
"""

import heapq
import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())
orders = []

for _ in range(N):
    orders.append(int(rl()))

# START_debug:
# print(orders)
# END___debug:


heap = []
for n in orders:
    # print("======================================== current heap: ", heap)

    if n == 0:
        if len(heap) == 0:
            # print("zero but empty: ", 0)
            print(0)
        else:
            # print("poped: ", -heapq.heappop(heap))
            print(-heapq.heappop(heap))
    else:
        heapq.heappush(heap, -n)
        # print("pushed: ", heap)
