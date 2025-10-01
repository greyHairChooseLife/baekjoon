import sys

a, b, c = [int(sys.stdin.readline()) for _ in range(3)]

multi = a * b * c


_0 = 0
_1 = 0
_2 = 0
_3 = 0
_4 = 0
_5 = 0
_6 = 0
_7 = 0
_8 = 0
_9 = 0


for ch in str(multi):
    if ch == "0":
        _0 += 1
    if ch == "1":
        _1 += 1
    if ch == "2":
        _2 += 1
    if ch == "3":
        _3 += 1
    if ch == "4":
        _4 += 1
    if ch == "5":
        _5 += 1
    if ch == "6":
        _6 += 1
    if ch == "7":
        _7 += 1
    if ch == "8":
        _8 += 1
    if ch == "9":
        _9 += 1

print(_0)
print(_1)
print(_2)
print(_3)
print(_4)
print(_5)
print(_6)
print(_7)
print(_8)
print(_9)
