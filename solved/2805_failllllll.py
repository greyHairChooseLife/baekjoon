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
- 두번째로 큰 나무 직전까지를 리스트에 담아놔
- 리스트에 나무랑 다음 나무랑 차이만큼으로 짤라봐.
    - 짤라놓은게 안충분하면 나무를 더 담아
    - 충분하면 이제 최소한으로 자를 수 있는 높이 찾아
        - 잘라놓은 애들중에 젤 작은애랑 마지막으로 확인한 나무랑 사이에서 이분탐색
        - 잘라놓은 애들중에 젤 작은애보다 큰 부분은 따놓은 당상
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


tree_length, obj = map(int, rl().split())
tree = list(map(int, rl().split()))

tree.sort()
tree.reverse()

# START_debug:
print(tree_length, obj, tree)
print("==============================입력 받고")
# END___debug:

# 두번째로 큰 나무 직전까지 리스트에 담아놔
cutted = [(0, tree[0])]
for tree_idx in range(1, len(tree)):
    if cutted[tree_idx - 1][1] > tree[tree_idx]:
        break
    cutted.append((tree_idx, tree[tree_idx]))


print(cutted)
print("==============================두번째로 큰 나무 직전까지 리스트에 담아놔")


def 이미_잘라놓은게_충분한가(accum, curr_tree):
    accum = accum.copy()
    tree_in_hand = 0
    for _, each_tree in accum:
        tree_in_hand += each_tree - curr_tree

    print("tree in hand", tree_in_hand)
    return tree_in_hand >= obj


low = 0
init_cutted_len = len(cutted)

for i, T in enumerate(tree[init_cutted_len:]):
    print("이번에 이 나무랑 비교 => ", T)
    if not 이미_잘라놓은게_충분한가(cutted, T):
        cutted.append((i + init_cutted_len, T))
    else:
        print("======================================== 충분쓰")
        low = T
        break

# - 충분하면 이제 최소한으로 자를 수 있는 높이 찾아
#     - 잘라놓은 애들중에 젤 작은애랑 마지막으로 확인한 나무랑 사이에서 이분탐색
#     - 잘라놓은 애들중에 젤 작은애보다 큰 부분은 따놓은 당상
cutted = [height for _, height in cutted]
print(cutted)

top = cutted[-1]
확보된나무 = sum([x - top for x in cutted])
필요나무 = obj - 확보된나무
print(low, top, 확보된나무, 필요나무)

while top > low:
    얻는나무 = len(cutted) * (top - low)
    print("흠..", top, low, 얻는나무, 필요나무)
    if 얻는나무 == 필요나무:
        break
    elif 얻는나무 < 필요나무:
        top -= (top - low) // 2
    # 더낮춰
    else:
        low += (top - low) // 2
    # 더높여


print("YES: ", top)
