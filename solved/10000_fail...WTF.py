"""
https://www.acmicpc.net/problem/10000


<요구사항>

<시간복잡도>
1초 == 1_0000_0000 연산
(N < 10,000 이어야 N^2 가능)

원의 개수 N(1 ≤ N ≤ 300,000)

==> N^2은 택도 없다.



<자연어로 풀기>
- 영역의 개수 얻기 조건
    1. 원 하나에 1개
    2. 3개 이상의 원 N개가 있을 때, N-1개의 지름 총합이 나머지 하나의 지름과 같다면 보너스 1개(발견시마다)
    3. 맨 마지막에 원들의 여집합으로 1개

- "2번" 조건을 어떻게 확인할 것이냐?
    1. n번째 원과 n+1번째 원이                             외접하면 n-1번째 원과 비교
    2. n번째 원과 n+1번째 원과 n+2번째 원이                외접하면 n-1번째 원과 비교
    3. n번째 원과 n+1번째 원과 n+2번째 원과 ... N번째 원이 외접하면 n-1번째 원과 비교
    4. 외접한 것이 끊기면 새롭게 기준삼아 비교
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())
Seeds = [tuple(map(int, rl().split())) for _ in range(N)]

# 원부터 만들어
Cs = []
for 중심, 반지름 in Seeds:
    Cs.append((중심 - 반지름, 중심 + 반지름))


# START_debug:
# print("==================== start: ", Cs)
# END___debug:


# 일단은 정렬을 해야해
Cs.sort(key=lambda x: (x[0], -x[1]))
print(Cs)


def get_지름(_tuple):
    # 하나만 주면 그것에 지름
    # 여럿 주면 지름들의 총합
    if isinstance(_tuple, tuple):
        return _tuple[1] - _tuple[0]
    else:
        return sum(t[1] - t[0] for t in _tuple)


counts = 0
stack = []
for C in Cs:
    print("==================== 시작")
    counts += 1

    if not stack:
        stack.append(C)
        print("stack: ", stack)
        continue

    if len(stack) == 1:
        if stack[0][0] != C[0]:
            stack.clear()
            stack.append(C)
            print("갈아치우고 새로 시작")
        else:
            stack.append(C)
    elif stack[-1][1] == C[0]:
        stack.append(C)  # 일단 넣고 봐
        if get_지름(stack[0]) == get_지름(stack[1:]):
            counts += 1
            stack.clear()
    else:
        stack.clear()
        stack.append(C)
        print("중간에 안맞으면 또 갈아치우고 새로 시작")
    print("stack: ", stack)

print(counts + 1)

# import sys

# input = sys.stdin.readline

# n = int(input())

# values = []
# for _ in range(n):
#     c, r = list(map(int, input().split()))
#     values.append(["L", c - r])
#     values.append(["R", c + r])
# values.sort(key=lambda p: (-p[1], p[0]), reverse=True)

# stack = []
# count = 1

# for value in values:
#     if value[0] == "L":
#         stack.append(value)
#     else:
#         cum_width = 0

#         while stack:
#             prev = stack.pop()

#             if prev[0] == "L":
#                 width = value[1] - prev[1]

#                 # 너비가 같으면 +2
#                 if width == cum_width:
#                     count += 2
#                 else:
#                     count += 1

#                 stack.append(["C", width])
#                 break

#             # 내부원
#             elif prev[0] == "C":
#                 cum_width += prev[1]

# print(count)

"""
2번 조건을 만족하고 났을때도 쌓인 원이 박살나지 않아야 한다. 여전히 사용될 수 있다.
"""
