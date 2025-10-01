"""
https://www.acmicpc.net/problem/10828
정수를 저장하는 스택을 구현한 다음, 입력으로 주어지는 명령을 처리하는 프로그램을 작성하시오.

명령은 총 다섯 가지이다.

push X: 정수 X를 스택에 넣는 연산이다.
pop: 스택에서 가장 위에 있는 정수를 빼고, 그 수를 출력한다. 만약 스택에 들어있는 정수가 없는 경우에는 -1을 출력한다.
size: 스택에 들어있는 정수의 개수를 출력한다.
empty: 스택이 비어있으면 1, 아니면 0을 출력한다.
top: 스택의 가장 위에 있는 정수를 출력한다. 만약 스택에 들어있는 정수가 없는 경우에는 -1을 출력한다.
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


class MyStack:
    def __init__(self):
        self._v = []

    def push(self, a):
        self._v.append(a)

    def pop(self):
        if len(self._v) == 0:
            print(-1)
        else:
            print(self._v[-1])
            self._v.pop()

    def size(self):
        print(len(self._v))

    def empty(self):
        if len(self._v) == 0:
            print(1)
        else:
            print(0)

    def top(self):
        if len(self._v) == 0:
            print(-1)
        else:
            print(self._v[-1])


orders = int(rl())

me = MyStack()

for _ in range(orders):
    order = rl().split()

    # print(me._v)

    match order[0]:
        case "push":
            me.push(order[1])
        case "pop":
            me.pop()
        case "size":
            me.size()
        case "empty":
            me.empty()
        case "top":
            me.top()
