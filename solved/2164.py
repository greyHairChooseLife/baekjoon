"""
https://www.acmicpc.net/problem/2164

<요구사항>
1~N이 카드가 있는데, 마지막 한장 남을 때까지 다음을 반복
- 꼭데기 버리기
- (버린 후) 꼭데기를 바닥으로 보내


<문제조건>
메모리 제한: 128 MB
첫째 줄에 정수 N(1 ≤ N ≤ 500,000)


<자연어로 풀기>
- 왜 이 문제가 que 문제일까?

- 반복:
    1. rear 버리고
    2. rear를 떼어내서,
    3. front에 갖다 붙인다.


<메모리 제한 생각해보기>
1. 배열 선언
    - 최대 500,000개 주소값을 담을 수 있다.
    - 500,000 * 8B (64b word size) ==> 4,000,000B ==> 4MB
2. 배열에 담길 값
    - 파이썬 정수는 가변 크기를 가지는데, 문제 조건의 가장 큰 수는 500_000 (28 B)
      print(sys.getsizeof(500_000))   # 28 bytes
    - 배열을 모두 가장 큰 수로 채우면 500,000 * 28B ==> 14,000,000B ==> 14MB

    따라서 합쳐보면 최대 28MB를 소모할 것이다.
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


# print(sys.getsizeof(500_000))


class FixedRingQue:
    def __init__(self, capacity):
        self.no = 0  # 현재 데이터 개수
        self.f_cursor = 0  # 맨 앞 커서
        self.r_cursor = 0  # 맨 뒤 커서
        self.capacity = capacity  # 고정 크기
        self.que = [None] * capacity  # 고정 크기

    def _set_cursor(self, order):
        match order:
            case "append":
                self.r_cursor += 1
                if self.r_cursor >= self.capacity:
                    self.r_cursor = 0
            case "rear_pop":
                self.r_cursor -= 1
                if self.r_cursor < 0:
                    self.r_cursor = self.capacity - 1
            case "prepend":
                self.f_cursor -= 1
                if self.f_cursor < 0:
                    self.f_cursor = self.capacity - 1
            case "front_pop":
                self.f_cursor += 1
                if self.f_cursor >= self.capacity:
                    self.f_cursor = 0

    def append(self, value):
        self.que[self.r_cursor] = value

        # 커서 및 데이터 개수 조정
        self._set_cursor("append")
        self.no += 1

    def prepend(self, value):
        self.que[self.f_cursor - 1] = value

        # 커서 및 데이터 개수 조정
        self._set_cursor("prepend")
        self.no += 1

    def front_pop(self):
        if self.no == 0:
            print(-1)
            return

        poped = self.que[self.f_cursor]

        # 커서 및 데이터 개수 조정
        self._set_cursor("front_pop")
        self.no -= 1

        return poped

    def rear_pop(self):
        if self.no == 0:
            print(-1)
            return

        poped = self.que[self.r_cursor - 1]

        # 커서 및 데이터 개수 조정
        self._set_cursor("rear_pop")
        self.no -= 1

        return poped

    def size(self):
        return self.no

    def empty(self):
        return True if self.no < 1 else False

    def front(self):
        if self.no < 1:
            print(-1)
        else:
            print(self.que[self.f_cursor])

    def back(self):
        if self.no < 1:
            print(-1)
        else:
            print(self.que[self.r_cursor - 1])


N = int(rl())
if N == 1:
    print(1)
    exit()

# myQue = FixedRingQue(500_000)
myQue = FixedRingQue(N)

for n in range(N, 0, -1):
    myQue.append(n)

# START_debug:
# print(myQue.que)
# print("very start cursor: front, rear", myQue.f_cursor, ",", myQue.r_cursor)
# myQue.front()
# myQue.back()
# print("====================")
# END___debug:


for i in range(N):
    myQue.rear_pop()
    if myQue.size() == 1:
        myQue.back()
        break

    poped = myQue.rear_pop()

    myQue.prepend(poped)
