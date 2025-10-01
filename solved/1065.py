"""
1. 반 나눠서 가운데부터 시작
2. 작아지는 왼쪽 값부터 소수인지 확인
3. 2.가 참이면 우측도 확인
4. 둘 다 소수면 출력(골드바흐 파티션)
"""

import sys

n = int(sys.stdin.readline())

if n <= 99:
    print(n)
    exit()

answer = 99

for i in range(100, n + 1):
    # 길이
    str_i = str(i)
    L = len(str_i)

    한수 = True
    mem_간격 = 0
    for j in range(L - 1):
        간격 = int(str_i[j]) - int(str_i[j + 1])
        if mem_간격 == 0 and j == 0:
            mem_간격 = 간격
        else:
            if 간격 != mem_간격:
                한수 = False

    if 한수:
        # print(i)
        answer += 1

print(answer)
