"""
https://www.acmicpc.net/problem/11724


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

"""

import sys
from collections import deque


def rl():
    return sys.stdin.readline().rstrip()


vertex, edge = [int(x) for x in rl().split()]
adjacency = [[] for _ in range(vertex + 1)]
in_queue = [False] * (vertex + 1)


for _ in range(edge):
    l, r = map(int, rl().split())
    # print(l, r)
    adjacency[l].append(r)
    adjacency[r].append(l)


# print(adjacency)
# print(in_queue)
# print("====================")


def bfs(start):
    queue = deque([start])
    in_queue[start] = True
    while queue:
        node = queue.popleft()
        for neighbor in adjacency[node]:
            if not in_queue[neighbor]:
                in_queue[neighbor] = True
                queue.append(neighbor)


counts = 0
for i in range(1, vertex + 1):
    if not in_queue[i]:
        bfs(i)
        counts += 1

print(counts)


# MEMO:: DFS
# MEMO:: DFS
# MEMO:: DFS
# MEMO:: DFS
# MEMO:: DFS
# MEMO:: DFS
# MEMO:: DFS
# MEMO:: DFS

# import sys


# def rl():
#     return sys.stdin.readline().rstrip()


# vertex, edges = map(int, rl().split())
# adjacency = [[] for _ in range(vertex + 1)]
# visited = [False] * (vertex + 1)

# for i in range(1, edges + 1):
#     l, r = map(int, rl().split())
#     adjacency[l].append(r)
#     adjacency[r].append(l)

# print(*adjacency, sep="\n")
# print("========================================")


# def dfs(start: int):
#     visited[start] = True
#     for neighbor in adjacency[start]:
#         if not visited[neighbor]:
#             visited[neighbor] = True
#             dfs(neighbor)


# counts = 0
# for i in range(1, vertex + 1):
#     if not visited[i]:
#         dfs(i)
#         counts += 1

# print(counts)
