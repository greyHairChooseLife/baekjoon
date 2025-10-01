"""
https://www.acmicpc.net/problem/2667
"""

import sys
from collections import defaultdict


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())
graph = defaultdict(list[int])

for i in range(N):
    _str = rl()
    for c in _str:
        graph[i].append(int(c))

# print(graph)

visited = defaultdict(list[bool])
for i in range(N):
    for j in range(N):
        visited[i].append(False)

# print(visited)
# print("====================")
# print(graph[0][0])
# print(graph[0][1])
# print(graph[1][0])


stack = []


def get_house_around(l, r):
    up = l - 1 >= 0
    down = l + 1 <= N - 1
    left = r - 1 >= 0
    right = r + 1 <= N - 1
    four_way = {
        "up": (l - 1, r),
        "down": (l + 1, r),
        "left": (l, r - 1),
        "right": (l, r + 1),
    }
    if not up:
        four_way.pop("up")
    if not down:
        four_way.pop("down")
    if not left:
        four_way.pop("left")
    if not right:
        four_way.pop("right")

    remain = list(four_way.values())

    return [move for move in remain if graph[move[0]][move[1]] == 1]


house_group = []
for i in range(N):
    for j in range(N):
        if not visited[i][j]:
            stack.append((i, j))
            house_group.append(0)
        while stack:
            l, r = stack.pop()
            if not visited[l][r]:
                visited[l][r] = True
                house_group[-1] = house_group[-1] + 1
                ## 그래프 상태 확인
                if graph[l][r] == 0:  # 집 없다.
                    house_group.pop()
                    break
                else:  # 집 있다.
                    around_house = get_house_around(l, r)
                    for h in around_house:
                        stack.append(h)
# print("house:", house_group)
# print(visited)
print(len(house_group), *sorted(house_group), sep="\n")
