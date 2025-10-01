"""
https://www.acmicpc.net/problem/2606
1. DFS
2. BFS

V: 1~V
"""

import sys
from collections import deque


def rl():
    return sys.stdin.readline().rstrip()


V = int(rl())
E = int(rl())
graph = {i: [] for i in range(V + 1)}
visited = [False for _ in range(V + 1)]

for _ in range(E):
    l, r = map(int, rl().split())
    graph[l].append(r)
    graph[r].append(l)


# print(graph)
# print(visited)

stack = []


def dfs(start):
    stack.append(start)
    while stack:
        node = stack.pop()
        if not visited[node]:
            visited[node] = True
            for ne in graph[node]:
                if not visited[ne]:
                    stack.append(ne)


# dfs(1)
# print(len([b for b in visited if b]) - 1)

queue = deque()


def bfs(start):
    queue.append(start)
    visited[start] = True
    while queue:
        node = queue.popleft()
        for ne in graph[node]:
            if not visited[ne]:
                queue.append(ne)
                visited[ne] = True


bfs(1)
print(len([b for b in visited if b]) - 1)
