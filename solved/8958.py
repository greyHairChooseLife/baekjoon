import sys

len = int(sys.stdin.readline())

for _ in range(len):
    result = sys.stdin.readline().strip()
    score = 0
    all = 0
    for ch in result:
        if ch == "O":
            score += 1
            all += score
        else:
            score = 0
    print(all)
