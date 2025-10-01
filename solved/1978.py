# 1000이하의 자연수가 n개 주어진다.
# 소수: 1보다 큰 자연수 중에서 1과 자기 자신만을 약수로 가지는 수

import sys

n = int(sys.stdin.readline())

arr = list(map(int, sys.stdin.readline().split()))

count_prime = n

for i in range(n):
    v = arr[i]
    if v == 1:
        count_prime -= 1
    for j in range(2, v):  # 1보다 크고 자기자신보다 작은 수들
        # print(j)
        if v % j == 0:  # 그중에 나눠떨어지는게 있으면(약수) 소수가 아니지.
            count_prime -= 1
            break

print(count_prime)
