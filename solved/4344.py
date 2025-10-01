import sys

len = int(sys.stdin.readline())

for _ in range(len):
    result = list(map(int, sys.stdin.readline().split()))
    count = result.pop(0)
    total = 0
    for v in result:
        total += v
    average = total / count

    up = 0
    low = 0
    for v in result:
        if v > average:
            up += 1
        else:
            low += 1

    print(f"{100 * (up / count):.3f}%")
