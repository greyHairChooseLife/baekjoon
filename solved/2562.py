import sys

max = 1
max_idx = 1

for idx in range(1, 10):
    input = int(sys.stdin.readline())
    if input > max:
        max = input
        max_idx = idx

print(max)
print(max_idx)
