"""
1. 반 나눠서 가운데부터 시작
2. 작아지는 왼쪽 값부터 소수인지 확인
3. 2.가 참이면 우측도 확인
4. 둘 다 소수면 출력(골드바흐 파티션)
"""

import sys

n = int(sys.stdin.readline())
arr = [int(sys.stdin.readline()) for _ in range(n)]


def isPrime(nbr):
    if nbr == 2:
        return True
    for i in range(2, nbr // 2 + 1):  # 1보다 크고 자기자신보다 작은 수들
        if nbr % i == 0:  # 그중에 나눠떨어지는게 있으면(약수) 소수가 아니지.
            return False
    return True


cache = {}

for v in arr:
    left = v // 2
    right = v // 2

    if v in cache:
        print(*cache[v])
        continue

    while left > 1:
        if isPrime(left) and isPrime(right):
            cache[v] = [left, right]
            print(left, right)
            break
        else:
            left -= 1
            right += 1
