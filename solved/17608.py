"""
https://www.acmicpc.net/problem/17608
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


class MyStack:
    def __init__(self):
        self._v = []

    def push(self, new):
        self._v.append(new)

    def push_and_remove_if_smaller_recursively(self, new):
        """
        # PSEUDO_CODE::
        if empty: push
        else recursively remove latest if smaller
        """

        def compare_and_remove():
            if self.top() <= new:
                self.pop()
                if not self.is_empty():
                    compare_and_remove()

        if not self.is_empty():
            compare_and_remove()
        self.push(new)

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
    block = int(rl())

    stk.push_and_remove_if_smaller_recursively(block)

print(len(stk._v))
