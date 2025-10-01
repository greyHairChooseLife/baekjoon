import heapq
import sys

sys.setrecursionlimit(1000000)  # 재귀 제한을 10,000으로 설정


def rl():
    return sys.stdin.readline().rstrip()


def u_find(x):
    if parent[x] != x:
        parent[x] = u_find(parent[x])
    return parent[x]


def u_union(x, y):
    px = u_find(x)
    py = u_find(y)
    if px != py:
        parent[px] = py


def u_same(x, y):
    return u_find(x) == u_find(y)


l_vertex, l_edges = map(int, rl().split())
# print(l_vertex, l_edges)

# 부모 초기화
parent = [i for i in range(l_vertex + 1)]
# print("부모 초기화", parent)


# A정점, B정점, 가중치
#  ==>
# 가중치, A정점, B정점
heap = []
for _ in range(l_edges):
    L, R, W = map(int, rl().split())
    heapq.heappush(heap, (W, L, R))
# print(heap)
# print("========================================setup ")

result = 0
while heap:
    # print("Before: parent", parent)
    W, L, R = heapq.heappop(heap)
    if not u_same(L, R):
        u_union(L, R)
        result += W

    # print("After:  parent", parent)
    # print("==================")


# print("\nResult", result)
print(result)
