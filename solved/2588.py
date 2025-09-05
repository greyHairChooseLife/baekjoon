import sys

a, b = [sys.stdin.readline().strip() for _ in range(2)]

삼 = int(a) * int(b[2])
사 = int(a) * int(b[1])
오 = int(a) * int(b[0])
육 = int(a) * int(b)

print(삼)
print(사)
print(오)
print(육)
