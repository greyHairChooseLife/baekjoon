"""
https://www.acmicpc.net/problem/11047
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


coin_types, goal = map(int, rl().split())
# print(coin_types, goal)

coin_values = [int(rl()) for _ in range(coin_types)]
# print(coin_values)

answer = 0
for _ in range(coin_types):
    c = coin_values.pop()
    quotient = goal // c
    remainer = goal % c
    answer += goal // c
    goal = remainer
    # print(c, quotient, remainer, goal)

    if goal == 0:
        break


# print("====================")
# print("answer:", answer)
print(answer)
