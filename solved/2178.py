"""
https://www.acmicpc.net/problem/2178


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


# 1. 입력 받기
N, M = map(int, rl().split())
maze = [list(rl()) for _ in range(N)]

# 2. 방문 체크 배열
visited = [[False] * M for _ in range(N)]

# 3. BFS를 위한 큐 준비
queue = deque()

# 4. 시작점 (0, 0)과 이동 칸 수(1) 큐에 넣기, 방문 체크
queue.append((0, 0, 1))  # (row, col, distance)
visited[0][0] = True

# 5. BFS 탐색
while queue:
    row, col, dist = queue.popleft()
    # 5-2. 도착점에 도달하면 출력 후 종료
    if row == N - 1 and col == M - 1:
        print(dist)
        break
    # 5-3. 네 방향 이동
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < N and 0 <= nc < M:
            if maze[nr][nc] == "1" and not visited[nr][nc]:
                queue.append((nr, nc, dist + 1))
                visited[nr][nc] = True
