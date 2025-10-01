"""
https://www.acmicpc.net/problem/1388
"""

import sys
from collections import defaultdict


def rl():
    return sys.stdin.readline().rstrip()


X, Y = map(int, rl().split())
graph = defaultdict(list[str])

for i in range(X):
    _str = rl()
    for c in _str:
        graph[i].append(c)

# print(graph)

visited = defaultdict(list[bool])
for i in range(X):
    for j in range(Y):
        visited[i].append(False)

# print(visited)
# print("====================")
# print(graph[0][0])
# print(graph[0][1])
# print(graph[1][0])


stack = []


def get_house_around(l, r, now):
    up = l - 1 >= 0
    down = l + 1 <= X - 1
    left = r - 1 >= 0
    right = r + 1 <= Y - 1
    four_way = {
        "up": (l - 1, r),
        "down": (l + 1, r),
        "left": (l, r - 1),
        "right": (l, r + 1),
    }
    if not up or now == "-":
        four_way.pop("up")
    if not down or now == "-":
        four_way.pop("down")
    if not left or now == "|":
        four_way.pop("left")
    if not right or now == "|":
        four_way.pop("right")

    remain = list(four_way.values())

    return [move for move in remain if graph[move[0]][move[1]] == now]


house_group = 0
for i in range(X):
    for j in range(Y):
        if not visited[i][j]:
            stack.append((i, j))
            house_group += 1
        while stack:
            l, r = stack.pop()
            if not visited[l][r]:
                visited[l][r] = True
                ## 그래프 상태 확인
                if graph[l][r] == "-":  # 종류 "-"
                    around_house = get_house_around(l, r, "-")
                    for h in around_house:
                        stack.append(h)
                else:  # 종류 "|"
                    around_house = get_house_around(l, r, "|")
                    for h in around_house:
                        stack.append(h)
print(house_group)
# print(visited)
# print(len(house_group), *sorted(house_group), sep="\n")
