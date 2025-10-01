"""
https://www.acmicpc.net/problem/11725

## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

"""

import sys

sys.setrecursionlimit(1000000)  # 재귀 제한을 10,000으로 설정


def rl():
    return sys.stdin.readline().rstrip()


K = int(rl())
# print(K)
l_list = {}

for _ in range(K - 1):
    l, r = map(int, rl().split())
    if l in l_list:
        l_list[l].append(r)
    else:
        l_list[l] = [r]
    if r in l_list:
        l_list[r].append(l)
    else:
        l_list[r] = [l]


# pprint(l_list)
plr = {}
son_mom = []


# for k, ele in l_list.items():
# print(k, ele)


def findFamily(p):
    children = l_list[p]
    plr[p] = [*children]

    for child in plr[p]:
        son_mom.append((child, p))
        # print("=========", child, p)
        # plr에 가서 child의 부모 삭제
        l_list[child].remove(p)
        if child not in plr:
            findFamily(child)


findFamily(1)

# print("==============================")
# print(plr)
son_mom.sort(key=lambda x: x[0])
for _, mom in son_mom:
    print(mom)
