import sys

T = int(sys.stdin.readline())
entry = [list(map(int, sys.stdin.readline().split())) for _ in range(T)]


for a, b in entry:
    print(a + b)
