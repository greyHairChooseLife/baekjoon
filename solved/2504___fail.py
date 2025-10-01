"""
https://www.acmicpc.net/problem/2504


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

- 결국은 합쳐야 써먹을 수 있다
    ==> stack 자료구조

- 일단 정상조합인지 확인부터(어차피 30개)

- 스택에 담아가면서,
    - 아귀가 맞는지 확인
        - 맞다면 이전거랑 소거하면서 연산을 스트링에 담는다.

- eval로 연산 스트링을 평가한다.

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


_input = rl()
# stack = [[pair, 0] for pair in _input]

# print(*_input, sep=" ")

calc = []
for s in _input:
    match s:
        case "(" | "[":
            calc.append([s, 0])

        case ")":
            if not calc or (calc[-1][0] != "A" and calc[-1][0] != "("):
                print(0)
                sys.exit()

            elif calc[-1][0] == "(":
                calc[-1] = ["A", 2]

            elif calc[-1][0] == "A":
                while calc[-1][0] == "A":
                    popped = calc.pop()
                    if not calc:
                        calc.append(popped)
                        break

                    if calc[-1][0] == "(":
                        calc[-1] = ["A", popped[1] * 2]

                    elif calc[-1][0] == "A":
                        calc[-1] = ["A", popped[1] + calc[-1][1]]

                    elif calc[-1][0] == "(" or calc[-1][0] == "[":
                        calc.append(popped)
                        break

                    else:
                        print(0)
                        sys.exit()

        case "]":
            if not calc or (calc[-1][0] != "A" and calc[-1][0] != "["):
                print(0)
                sys.exit()

            elif calc[-1][0] == "[":
                calc[-1] = ["A", 3]

            elif calc[-1][0] == "A":
                while calc[-1][0] == "A":
                    popped = calc.pop()
                    if not calc:
                        calc.append(popped)
                        break

                    if calc[-1][0] == "[":
                        calc[-1] = ["A", popped[1] * 3]

                    elif calc[-1][0] == "A":
                        calc[-1] = ["A", popped[1] + calc[-1][1]]

                    elif calc[-1][0] == "(" or calc[-1][0] == "[":
                        calc.append(popped)
                        break

                    else:
                        print(0)
                        sys.exit()


if len(calc) > 1:
    print(0)
else:
    print(calc[0][1])
