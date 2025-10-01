"""
https://www.acmicpc.net/problem/1904
'a'
'bb'
15746

홀짝이 나눠지나?

(전체 M중에 두칸짜리를 N번 쓸 때 한칸짜리는 몇가지 경우가 나오냐?)

===== 1
a
===== 2
aa
bb
===== 3
aaa
bba
abb
===== 4
aaaa
bbaa
abba
aabb
bbbb
===== 5
aaaaa
bbaaa
abbaa
aabba
bbbba

aaabb
bbabb
abbbb

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())

# print(N)
dp: list[int] = [0] * (1_000_000 + 1)
dp[1] = 1
dp[2] = 2

for i in range(3, N + 1):
    if not dp[i]:
        dp[i] = (dp[i - 2] + dp[i - 1]) % 15746

print(dp[N])
