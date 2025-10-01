"""
https://www.acmicpc.net/problem/9663
2차원 배열 문제인듯
퀸 하나 들어가면,
- 해당 배열은 싹 지운다.
- 해당 idx는 싹 지운다.
- 한칸 아래 배열로 내려가며 대각선 싹 지운다.
- 하위 배열로 시작할 때 상위 배열은 싹 지운다. (어차피 한번 거쳐가면서 다 확인함)
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())


def get_new_arr():
    arr = []
    # 2차원 배열 만들기
    for _ in range(N):
        arr.append(["." for _ in range(N)])
    return arr


arr = get_new_arr()

# arr = []
# # 2차원 배열 만들기
# for i in range(N):
#     arr.append([0 for _ in range(N)])


def print_board(x, y):
    print(f">>>>>>>>>>>>>>>>>>>> {x},{y}")
    for i in range(len(arr)):
        print(*arr[i], sep=" ")
    print()


# 해당 배열은 싹 지운다.
def clear_cur_arr(arr):
    for i in range(N):
        arr[i] = "X"
    return arr


# 해당 idx는 싹 지운다.
def clear_same_idx(y):
    for i in range(N):
        arr[i][y] = "X"


# 대각선도 지운다.
def clear_diagonal(x, y):
    def over_edge(_x, _y):
        if _x < 0 or _y < 0 or _x >= N or _y >= N:
            return True

    # ++
    _x = x
    _y = y
    while True:
        _x += 1
        _y += 1
        if not over_edge(_x, _y):
            arr[_y][_x] = "X"
        else:
            break
    # +-
    _x = x
    _y = y
    while True:
        _x += 1
        _y -= 1
        if not over_edge(_x, _y):
            arr[_y][_x] = "X"
        else:
            break

    # -+
    _x = x
    _y = y
    while True:
        _x -= 1
        _y += 1
        if not over_edge(_x, _y):
            arr[_y][_x] = "X"
        else:
            break
    # --
    _x = x
    _y = y
    while True:
        _x -= 1
        _y -= 1
        if not over_edge(_x, _y):
            arr[_y][_x] = "X"
        else:
            break


def place_Q(x, y):
    if arr[y][x] == "X":
        return False
    arr[y] = clear_cur_arr(arr[y])
    clear_same_idx(x)
    clear_diagonal(x, y)
    arr[y][x] = "O"  # 2 means Queen
    return True


실패지점캐시 = []


def play_Q_game(start_x, start_y):
    win_counts = 0
    fail_places = []

    while True:
        q_count = N

        for i in range(N):
            for j in range(N):
                # 상단에 있으면 건너뛰어
                # 동일선에 있으면서 왼쪽에 있으면 건너뛰어
                if i < start_x or (i == start_x and j < start_y):
                    continue

                placed = place_Q(j, i)  # 사람처럼 놔라
                if placed:
                    # START_debug:
                    print_board(i, j)
                    # END___debug:
                    q_count -= 1

        if q_count == 0:
            win_counts += 1
        else:
            fail_places.append([i, j])

        print(fail_places)


how_many_win = 0

for i in range(N):
    for j in range(N):
        print(f"======================================== game start at {i},{j}")
        arr = get_new_arr()
        is_win = play_Q_game(i, j)
        if is_win == "win":
            how_many_win += 1
            print(f"is_win: {is_win}")
        else:
            print(f"is_win: {is_win}")
    # START_debug:
    # 일단 한판만
    # break
    # END___debug:

print(f"how_many_win: {how_many_win}")
