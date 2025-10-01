"""
https://www.acmicpc.net/problem/2812


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

- stack 하나 선언하고
    - [idx, value]형태로 집어 넣을 것
    - 마지막에 idx로 정렬해서 정답 출력


- 9만 훑어도 괜찮냐?
    - Yes: 필요한 만큼 출력
    - No: 아래로

- 8까지 훑으면 괜찮냐?
    - Yes: 개수보고 뒤에서부터 stack에 넣어
    - No: 아래로

- (반복)

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


num_len, remove_len = [int(x) for x in rl().split()]
need_len = num_len - remove_len
num_str = rl()

num_stack = []
all_done = False
for n in range(9, 0, -1):
    if all_done:
        break
    this_n_stack = [
        (idx, value) for idx, value in enumerate(num_str) if int(value) == n
    ]
    if not this_n_stack:
        continue

    len_old_with_new = len(num_stack) + len(this_n_stack)
    if len_old_with_new < need_len:
        num_stack.extend(this_n_stack)

    elif len_old_with_new > need_len:
        counts = len(num_stack)
        for v in this_n_stack[::-1]:
            num_stack.append(v)
            counts += 1
            if counts == need_len:
                all_done = True

    elif len_old_with_new == need_len:
        num_stack.extend(this_n_stack)
        all_done = True

sorted_stack = sorted(num_stack, key=lambda x: x[0])  # index로 정렬
print(*[v for _, v in sorted_stack], sep="")
