"""
https://www.acmicpc.net/problem/2637

"""

# import sys


# def rl():
#     return sys.stdin.readline().rstrip()


# N = int(rl())
# _len = int(rl())

# graph = {}

# for _ in range(_len):
#     result, input, count = map(int, rl().split())
#     # print(result, input, count)
#     if result not in graph:
#         graph[result] = [(input, count)]
#     else:
#         graph[result].append((input, count))

# # print(graph)
# # print("==============================")


# fin = graph[N]
# basics = [i for i in range(1, N) if i not in graph]

# # print(fin)

# while True:
#     for name, count in fin:
#         if name not in basics:
#             fin = [e for e in fin if e[0] != name]  # 제거
#             fin.extend([(l, r * count) for l, r in graph[name]])

#     fin_keys = set([key for key, _ in fin])
#     if all(key in basics for key in fin_keys):
#         break

# # print(fin)

# # fin.sort(key=lambda x: x[0])

# for name in basics:
#     accum = 0
#     for l, r in fin:
#         if l == name:
#             accum += r

#     print(name, accum)
import sys
from collections import deque

input = sys.stdin.readline
n = int(input())
m = int(input())
adj = [[] for _ in range(n + 1)]  # X -> (Y, K)
indeg = [0] * (n + 1)
is_target = [False] * (n + 1)  # 타깃(조립품) 표시
for _ in range(m):
    X, Y, K = map(int, input().split())
    adj[X].append((Y, K))
    indeg[Y] += 1
    is_target[X] = True  # 타깃으로 등장 = 조립품
need = [0] * (n + 1)
need[n] = 1  # 완제품 1개 필요
q = deque([n])
while q:
    x = q.popleft()
    for y, k in adj[x]:
        need[y] += need[x] * k
        indeg[y] -= 1
        if indeg[y] == 0:
            q.append(y)
# 기본 부품(타깃으로 한 번도 등장 X)만 출력
for i in range(1, n):
    if not is_target[i]:
        print(i, need[i])
