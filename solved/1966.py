"""
https://www.acmicpc.net/problem/1966


## 요구사항


## 시간복잡도

1초 == 100_000_000 연산
(N < 10_000 이어야 N^2 가능)




## 자연어로 풀기

"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


cases_len = int(rl())

jobs = []
for _ in range(cases_len):
    docs_len, target_idx = [int(x) for x in rl().split()]
    docs = [(i, int(x)) for i, x in enumerate(rl().split())]
    jobs.append([docs_len, target_idx, docs])
# START_debug:
# docs_len, target_idx = [int(x) for x in rl().split()]
# docs = [(i, int(x)) for i, x in enumerate(rl().split())]
# jobs.append([docs_len, target_idx, docs])
# END___debug:


# START_debug:
# print(*jobs, sep="\n")
# print("==============================\n")
# END___debug:

for docs_len, target_idx, docs in jobs:
    print_count = 0
    while docs:
        sorted_doc = sorted(docs, key=lambda x: x[1])
        if sorted_doc[-1][1] > docs[0][1]:
            docs.append(docs.pop(0))

        else:
            print_count += 1
            if docs[0][0] == target_idx:
                print(print_count)
                break
            else:
                docs.pop(0)
