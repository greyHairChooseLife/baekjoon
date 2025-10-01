"""
https://www.acmicpc.net/problem/10815


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


entries_len = int(rl())
entries = [int(x) for x in rl().split()]
obj_len = int(rl())
objs = [int(x) for x in rl().split()]

# 탐색을 빨리 할라면 정렬이 되어있어야해
entries.sort()

# START_debug:
# print(entries_len)
# print(entries)
# print(obj_len)
# print(objs)
# END___debug:


# 이분탐색
def is_value_contain(arr, v):
    s = 0
    e = len(arr) - 1
    while s <= e:
        mid = (s + e) // 2
        if arr[mid] == v:
            return True
        elif arr[mid] > v:
            e = mid - 1
        else:
            s = mid + 1
    return False


ans = []
for OBJ in objs:
    ans.append(is_value_contain(entries, OBJ))

print(*[int(a) for a in ans])
