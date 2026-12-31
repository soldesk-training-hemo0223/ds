""" 챕터 02 — 가위바위보 v2: 입력 검사 """

import random

random.seed(3)  # 결과고정 실제 게임에서는 삭제

손 = ["가위", "바위", "보"]
이김 = {"가위": "보", "바위": "가위", "보": "바위"}

# TODO 1. 입력받은 값의 앞뒤 공백을 제거한다 — .strip()
user = input('가위바위보 중 하나: ').strip()

# TODO 2. 입력값이 손 리스트에 없으면 형식 오류를 출력하고 판정하지 않는다 — not in
#         판정보다 먼저 검사한다
#         출력 예: 형식 오류 — 가위 · 바위 · 보가 아닌 입력: '주먹'

if user not in 손:
    print(f'형식 오류 - 가위바위보가 아닌 입력: {user!r}')
else:
    com = random.choice(손)
    if user == com:
        result = '무승부'
    elif 이김[user] == com:
            result = '승리'
    else:
        result = '패배'
    print(f'사용자: {user}, 컴퓨터: {com}\n -> {result}')