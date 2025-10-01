"""
https://www.acmicpc.net/problem/1920


<요구사항>
모든 정수의 범위는 -2^31 보다 크거나 같고 2^31
==> signed int

<시간복잡도>
1초 == 1_0000_0000 연산
(N < 10,000 이어야 N^2 가능)

주어지는 배열이 모두 각각 <=100,000

==> N^2은 택도 없다.



<자연어로 풀기>
- 정렬해놓고
    sort 또는 sorted는 O(N)
- 이분탐색

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


locks_len = int(rl())
locks = list(map(int, rl().split()))
keys_len = int(rl())  # N
keys = list(map(int, rl().split()))

locks.sort()

# START_debug:
# print("L  : ", locks)
# print("key: ", keys)
# END___debug:


for key in keys:
    start_cursor = 0
    end_cursor = locks_len - 1
    is_found = False
    while start_cursor <= end_cursor:
        mid = (start_cursor + end_cursor) // 2  # 뭐 왼쪽이든 뭐든 상관 없다
        if locks[mid] == key:
            is_found = True
            break
        elif locks[mid] > key:
            end_cursor = mid - 1
        else:
            start_cursor = mid + 1
    print(1 if is_found else 0)
