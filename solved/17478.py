"""
https://www.acmicpc.net/problem/17478
"""

import sys


def rl():
    return sys.stdin.readline().rstrip()


N = int(rl())

INTRO = [
    "어느 한 컴퓨터공학과 학생이 유명한 교수님을 찾아가 물었다.",
    '"재귀함수가 뭔가요?"',
]

또 = [
    '"잘 들어보게. 옛날옛날 한 산 꼭대기에 이세상 모든 지식을 통달한 선인이 있었어.',
    "마을 사람들은 모두 그 선인에게 수많은 질문을 했고, 모두 지혜롭게 대답해 주었지.",
    '그의 답은 대부분 옳았다고 하네. 그런데 어느 날, 그 선인에게 한 선비가 찾아와서 물었어."',
    '____"재귀함수가 뭔가요?"',
]
답변 = ['"재귀함수는 자기 자신을 호출하는 함수라네"']
퇴장 = ["라고 답변하였지."]


def depth_print(depth, W_arr):
    depth_added = [depth * "____" + x for x in W_arr]
    print(*depth_added, sep="\n")


def ff(idx, N):
    if idx == 0:
        depth_print(idx, INTRO)

    if idx == N:
        depth_print(idx, 답변)
        depth_print(idx, 퇴장)
        return
    else:
        depth_print(idx, 또)
        idx += 1
        ff(idx, N)
        idx -= 1
        depth_print(idx, 퇴장)


ff(0, N)
