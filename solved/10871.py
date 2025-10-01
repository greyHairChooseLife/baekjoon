import sys

n, x = map(int, sys.stdin.readline().split())
A = list(map(int, sys.stdin.readline().split()))


smalls = []

for value in A:
    if value < x:
        smalls.append(value)

print(*smalls)
