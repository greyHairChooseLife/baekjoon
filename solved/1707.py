"""
https://www.acmicpc.net/problem/1707


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

"""

import sys
from typing import Any


def rl():
    return sys.stdin.readline().rstrip()


case_len = int(rl())
cases = []

for _ in range(case_len):
    V, E = map(int, rl().split())
    cases.append([V, E, []])
    for _ in range(E):
        x, y = map(int, rl().split())
        cases[-1][2].append([x, y])


# print(*cases, sep="\n")
# print("====================")

for case in cases:
    graph = {}
    visited: list[Any] = [None]
    V, E, Es = case

    # graph 초기화
    for i in range(1, V + 1):
        graph[i] = []
        visited.append(False)

    for x, y in Es:
        graph[x].append(y)
        graph[y].append(x)

    # START_debug:
    # print("graph  :", graph)
    # print("visited:", visited)
    # print("==================== graph, visited 초기화 완료")
    # END___debug:

    answer = ""
    stack = []
    for i in range(1, V + 1):
        if visited[i]:
            continue
        stack.append(i)
        while stack:
            popped = stack.pop()
            if not visited[popped]:
                visited[popped] = "Red"
            for neighbor in graph[popped]:
                if visited[neighbor] and visited[neighbor] == visited[popped]:
                    answer = "NO"
                    break
                if not visited[neighbor]:
                    stack.append(neighbor)
                    visited[neighbor] = "Red" if visited[popped] == "Blue" else "Blue"

            if answer:
                break

    print(answer if answer else "YES")
