"""
https://www.acmicpc.net/problem/9251

https://www.youtube.com/watch?v=EAXDUxVYquY
input:
ACAYKP
CAPCAK
"""

import sys
from typing import Any


def rl():
    return sys.stdin.readline().rstrip()


str_a = list(rl())
str_b = list(rl())

dp: list[Any] = [[0] * (len(str_a) + 1) for _ in range(len(str_b) + 1)]


# START_debug:
# for i, d in enumerate(dp):
#     for j, _ in enumerate(d):
#         if not j and not i:
#             print("     ", "  ".join(str_a))
#         if not j:
#             print(str_b[i - 1] if i > 0 else " ", end=" ")
#     print(d)
# print("====================")
# END___debug:

for r in range(1, len(str_a) + 1):
    for c in range(1, len(str_b) + 1):
        if str_b[c - 1] == str_a[r - 1]:
            dp[c][r] = dp[c - 1][r - 1] + 1
        else:
            dp[c][r] = max(dp[c][r - 1], dp[c - 1][r])

# START_debug:
# for i, d in enumerate(dp):
#     for j, _ in enumerate(d):
#         if not j and not i:
#             print("     ", "  ".join(str_a))
#         if not j:
#             print(str_b[i - 1] if i > 0 else " ", end=" ")
#     print(d)
# print("====================")
# END___debug:

print(dp[-1][-1])
