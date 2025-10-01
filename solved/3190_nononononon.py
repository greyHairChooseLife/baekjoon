"""
https://www.acmicpc.net/problem/3190


<요구사항>

<시간복잡도>
1초 == 1_0000_0000 연산
(N < 10,000 이어야 N^2 가능)

보드의 크기 N(2 ≤ N ≤ 100)
사과의 개수 K(0 ≤ K ≤ 100)
뱀의 방향 변환 횟수 L(1 ≤ L ≤ 100)

==> 두가지 까진 중첩 for문 가능허용인가?

이동: 이미 정렬되어있다.


<자연어로 풀기>

- 머리는 계속 전진한다. 즉, 매 초 1개 좌표만 존재한다.
    ==> 1차원 배열
- 몸통은 매 초 2개 이상의 좌표에 존재한다.
    ==> 2차원 배열
- 벽은 가만 있다.
    ==> 고정된 배열 또는 x, y 각각 기준 상수가 있다.

- 이때 어느 한순간 머리의 좌표가 몸통의 좌표 또는 벽의 좌표와 같다면 그때 게임이 끝난다.

그럼 어떻게 문제를 푸냐,

1. 이동경로를 및 사과의 위치 조건을 통해 매 초 머리/몸통의 좌표를 얻는다.
2. 머리/몸통 및 벽과의 좌표 비교를 통해 게임이 끝난는지 여부를 확인한다.

"""

import sys
from typing import Literal


def rl():
    return sys.stdin.readline().rstrip()


board_size = int(rl())
apple_count = int(rl())
apples = [list(map(int, rl().split())) for _ in range(apple_count)]

move_count = int(rl())
_moves = [rl().split() for _ in range(move_count)]
moves: dict[int, str] = dict((int(l), r) for l, r in _moves)

# START_debug:
print(apples)
print(moves)
# END___debug:

sec = 0
head = []
body = []

head_idx = (0, 0)
head_direction: Literal["R", "L", "U", "D"] = "R"
body_idx = (0, 0)
body_length = 0


def get_moved_head(pos, sec):
    """
    pos: 현재 좌표 tuple
    sec: 현재 시간 int
    """
    move_guide_key = min(
        [k for k in moves.keys() if k >= sec]
    )  # 과거는 제외한 것 중 (현재 포함)가장 가까운 것을 얻기

    # 만약 현재시간과 move_guide_key가 일치하면 꺽고 전진,
    # 차이가 나면 걍 한칸 전진
    if move_guide_key == sec:
        # moves[move_guide_key]
        # 와 이거 머리 방향 바꾸는 것도 맵핑 해줘야하네
        pass
    else:
        pass


get_moved_head("", 3)


while True:
    sec += 1
    moved_head = head_idx
    head.append(head)
    break
