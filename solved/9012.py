"""
https://www.acmicpc.net/problem/9012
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
        return self._v.pop() if not self.is_empty() else "EMPTY"

    def get_size(self):
        return len(self._v)

    def is_empty(self):
        return self.get_size() == 0

    def top(self):
        return self._v[-1] if not self.is_empty() else "EMPTY"

    def sum(self):
        return sum(self._v)

    def flush(self):
        self._v.clear()


stk = MyStack()

N = int(rl())

for i in range(N):
    calls = rl()

    if len(calls) % 2 == 1:
        print("NO")
        continue

    for call in calls:
        if call == "(":
            stk.push(call)

        elif call == ")":
            if stk.is_empty():
                print("NO")
                break
            else:
                stk.pop()

    else:
        print("YES" if stk.is_empty() else "NO")
        stk.flush()
