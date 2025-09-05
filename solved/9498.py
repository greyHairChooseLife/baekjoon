# 시험 점수를 입력받아 90 ~ 100점은 A, 80 ~ 89점은 B, 70 ~ 79점은 C, 60 ~
# 69점은 D, 나머지 점수는 F를 출력하는 프로그램을 작성하시오.
import sys

s = int(sys.stdin.readline())


def print_and_exit(sign):
    print(sign)
    sys.exit()


if s < 60:
    print_and_exit("F")
if s < 70:
    print_and_exit("D")
if s < 80:
    print_and_exit("C")
if s < 90:
    print_and_exit("B")
else:
    print_and_exit("A")
