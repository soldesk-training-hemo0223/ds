""" 챕터 02 - 가위바위보 v1: 판정 """

import random

#random.seed(3)  # 결과고정. 실제 게임에서는 이 줄을 삭제

손 = ["가위", "바위", "보"]

# TODO 1. 사용자의 손을 input() 으로 입력받는다
user = input('가위바위보 중 하나: ')
# TODO 2. 컴퓨터의 손을 random.choice(손) 으로 고른다
com = random.choice(손)
# TODO 3. 무승부 → 승리 → 패배 순서로 판정해 출력한다
#         출력 예: 사용자 바위 · 컴퓨터 가위 → 승리

if user == com:
    result = '무승부'
elif (user == '가위' and com == '보') or \
     (user == '바위' and com == '가위') or\
     (user == '보' and com == '바위'):
    result = '승리'
else:
    result = '패배'

print(f'사용자: {user}, 컴퓨터: {com}\n -> {result}')