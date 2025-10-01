"""
https://www.acmicpc.net/problem/2628
- 각각이 가로 세로 길이를 측정하는 표시가 된다.
- 가장 작은 0부터 가장 큰 길이까지 다음 표시 사이의 간격이 가로 또는 세로 길이가 된다.
- 조각들의 사이즈를 전부 비교
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


w, h = map(int, rl().split())
n = int(rl())

if n == 0:
    print(w * h)
    exit()

h_pick_arr = [h]
w_pick_arr = [w]

# print(w, h, n)

for _ in range(n):
    _direction, _len = map(int, rl().split())
    if _direction == 0:
        h_pick_arr.append(_len)
    else:
        w_pick_arr.append(_len)

h_pick_arr.sort()
w_pick_arr.sort()
# print(h_pick_arr)
# print(w_pick_arr)


def return_interval_list(arr: list):
    _last = 0
    _intervals = []
    for i in range(len(arr)):
        _intervals.append(arr[i] - _last)
        _last = arr[i]

    return _intervals


# my = return_interval_list(h_pick_arr)
# print(f"re: {my}")


h_arr = return_interval_list(h_pick_arr)
w_arr = return_interval_list(w_pick_arr)

entry = []
for h in h_arr:
    for w in w_arr:
        entry.append(h * w)

# print(entry)
print(max(entry))
