import sys

x, y, w, h = list(map(int, sys.stdin.readline().split()))

entry = [x, y, w - x, h - y]

print(min(entry))
