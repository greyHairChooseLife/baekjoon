"""
https://www.acmicpc.net/problem/1260
1. DFS
2. BFS

V: 1~V
"""

import sys
from collections import deque


def rl():
    return sys.stdin.readline().rstrip()


V, E, S = map(int, rl().split())

graph = {}
for i in range(1, V + 1):
    graph[i] = []

for _ in range(E):
    l, r = map(int, rl().split())
    graph[l].append(r)
    graph[r].append(l)

for i in range(1, V + 1):
    graph[i] = sorted(graph[i])

# pprint(graph)
# print("====================")


# DFS
DFS_visited = [False] * (V + 1)
stack = []


def dfs(start):
    result = ""
    stack.append(start)
    while stack:
        node = stack.pop()
        if not DFS_visited[node]:
            result += str(node) + " "
            DFS_visited[node] = True
            for ne in graph[node][::-1]:
                if DFS_visited[ne] != True:
                    stack.append(ne)

    return result


# BFS
BFS_visited = [False] * (V + 1)
queue = deque([])
BFS_result = []


def bfs(start):
    result = ""
    queue.append(start)
    BFS_visited[start] = True
    while queue:
        node = queue.popleft()
        result += str(node) + " "
        for ne in graph[node]:
            if BFS_visited[ne] != True:
                queue.append(ne)
                BFS_visited[ne] = True

    return result


print(dfs(S))
print(bfs(S))
