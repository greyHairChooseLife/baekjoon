"""
https://www.acmicpc.net/problem/2805


## 요구사항

나무를 최소한으로 가져가고싶다
모든 정수의 범위는 -2^31 보다 크거나 같고 2^31
==> signed int


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)

나무의 수 N
    1 ≤ N ≤ 1,000,000
    ==>O(n)정렬 가능

가져가려고 하는 나무의 길이 M
    1 ≤ M ≤ 2,000,000,000



## 자연어로 풀기

- 일단 나무를 정렬해 => O(n)
- 젤 큰 나무 기준으로 이분탐색
    - 시도해보는 높이 기준으로 나무 싹다 잘라서 잘린거 합치고, 그걸 필요한 나무랑 비교
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


namu_len, need = [int(x) for x in rl().split()]
namu = [int(x) for x in rl().split()]

namu.sort(reverse=True)

# START_debug:
# print(namu_len)
# print(need)
# print(namu)
# END___debug:


top = namu[0]
bot = 0

# print(top)


def sum_of_namu(cut, namu):
    return sum((h - cut) for h in namu if h > cut)


while bot <= top:
    mid = (top + bot) // 2  # 나무 자르는 높이
    cutted = sum_of_namu(mid, namu)
    if cutted == need:
        ans = mid
        break
    elif cutted > need:
        ans = mid
        bot = mid + 1
    else:
        top = mid - 1

print(ans)
