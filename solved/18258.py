"""
https://www.acmicpc.net/problem/18258

<요구사항>
push X: 정수 X를 큐에 넣는 연산이다.
pop: 큐에서 가장 앞에 있는 정수를 빼고, 그 수를 출력한다. 만약 큐에 들어있는 정수가 없는 경우에는 -1을 출력한다.
size: 큐에 들어있는 정수의 개수를 출력한다.
empty: 큐가 비어있으면 1, 아니면 0을 출력한다.
front: 큐의 가장 앞에 있는 정수를 출력한다. 만약 큐에 들어있는 정수가 없는 경우에는 -1을 출력한다.
back: 큐의 가장 뒤에 있는 정수를 출력한다. 만약 큐에 들어있는 정수가 없는 경우에는 -1을 출력한다.

<문제조건>
메모리 제한: 512 MB
주어지는 명령의 수: N (1 <= N <= 2,000,000)
주어지는 정수:      n (1 <= n <=   100,000)


<자연어로 풀기>

- Fixed Ring Que로 만들어봐야겠다. front/back만 찾는것은 O(1)
- 메모리 제한 생각해보기: 최대한의 메모리를 사용한다고 했을 때에도 메모리 제한에 걸리지 않는가?
    1. 배열 선언
        - 최대 2,000,000개를 담을 수 있다.
        - 2백만개의 주소값이 담겨야한다.
        - 2,000,000 * 8B (64b word size) ==> 16,000,000B ==> 16MB
    2. 배열에 담길 값
        - 파이썬 정수는 가변 크기를 가지는데, 문제 조건의 가장 큰 수는 100_000 (28 B)
          print(sys.getsizeof(100_000))   # 28 bytes
        - 배열을 모두 가장 큰 수로 채우면 2,000,000 * 28B ==> 56,000,000B ==> 56MB

    따라서 합쳐보면 최대 72MB를 소모할 것이다.

<실제로 사용된 메모리>
144292 KB
왜이래 차이가 나냐?

### 실제 메모리 사용량 계산 예시

- File Path: ✨ Queue Problem Counterexample Input Output, 151:158
  ```codecompanion
  ### 실제 메모리 사용량 계산 예시

  - 리스트(2,000,000개):
    `sys.getsizeof([None]*2_000_000)` → 약 16MB~17MB (포인터 배열)
  - 각 정수 객체(최대 2,000,000개):
    각 int 객체가 약 28바이트라면 2,000,000 * 28 = 56MB
  - 리스트 오버헤드, 클래스 인스턴스, 입력 버퍼, 기타 등등 합치면
    실제로 100MB~150MB까지도 충분히 나올 수 있음.
  ```
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


print(sys.getsizeof([None] * 2_000_000))  # 16MB + 56B 메타데이터 등
# print(sys.getsizeof(100_000))


class FixedRingQue:
    def __init__(self, capacity):
        self.no = 0  # 현재 데이터 개수
        self.f_cursor = 0  # 맨 앞 커서
        self.r_cursor = 0  # 맨 뒤 커서
        self.capacity = capacity  # 고정 크기
        self.que = [None] * capacity  # 고정 크기

    def _set_cursor(self, order):
        if order == "push":
            self.r_cursor += 1
            if self.r_cursor >= self.capacity:
                self.r_cursor = 0
        else:
            self.f_cursor += 1
            if self.f_cursor >= self.capacity:
                self.f_cursor = 0

    def push(self, value):
        self.que[self.r_cursor] = value

        # 커서 및 데이터 개수 조정
        self._set_cursor("push")
        self.no += 1

    def pop(self):
        if self.no == 0:
            print(-1)
            return

        poped = self.que[self.f_cursor]

        # 커서 및 데이터 개수 조정
        self._set_cursor("pop")
        self.no -= 1

        print(poped)
        # return poped

    def size(self):
        print(self.no)

    def empty(self):
        if self.no < 1:
            print(1)
        else:
            print(0)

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

myQue = FixedRingQue(2_000_000)
# START_debug:
# myQue = FixedRingQue(5)
# END___debug:

for _ in range(N):
    order = rl().split()

    # START_debug:
    # print("========================================", order)
    # END___debug:

    match order[0]:
        case "push":
            myQue.push(order[1])
        case "pop":
            myQue.pop()
        case "size":
            myQue.size()
        case "empty":
            myQue.empty()
        case "front":
            myQue.front()
        case "back":
            myQue.back()

    # START_debug:
    # print("que: ", myQue.que)
    # print("cursors: ", myQue.f_cursor, "and", myQue.r_cursor)
    # END___debug:
