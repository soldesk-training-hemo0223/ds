""" 챕터 02 — 가위바위보 v3: 3판2선승제 """

import random

random.seed(3)

hand = ["가위", "바위", "보"]
victory = {"가위": "보", "바위": "가위", "보": "바위"}

u_score = 0
c_score = 0
round = 0

while u_score < 2 and c_score < 2: # 어느 한쪽이 2점이 될 때까지 반복한다
    user = input('가위바위보 중 하나: ').strip()

    if user in hand:
        com = random.choice(hand)
        round += 1
        if user == com:
            result = '무승부'
        elif victory[user] == com:
                result = '승'
                u_score += 1
        else:
            result = '패'
            c_score += 1
        print(f'사용자: {user}, 컴퓨터: {com}\n-> {result} (점수: {u_score}:{c_score})')
        continue
    else:
        user not in hand
        print(f'형식 오류 - 가위바위보가 아닌 입력: {user!r}')
        continue
    break

print()
print(f'최종 결과: {result} (점수 {u_score}:{c_score})')



""" 밑에는 해답 """

""" import random

random.seed(3)

hand = ["가위", "바위", "보"]
victory = {"가위": "보", "바위": "가위", "보": "바위"}

u_score = 0
c_score = 0
round = 0

while u_score < 2 and c_score < 2: # 어느 한쪽이 2점이 될 때까지 반복한다
    user = input('가위바위보 중 하나: ').strip()
    if user not in hand:
        print(f'형식 오류 - 가위바위보가 아닌 입력: {user!r}')
        continue

    if user in hand:
        com = random.choice(hand)
        round += 1
        if user == com:
            result = '무승부'
        elif victory[user] == com:
                result = '승'
                u_score += 1
        else:
            result = '패'
            c_score += 1
        print(f'사용자: {user}, 컴퓨터: {com}\n-> {result} (점수 {u_score}:{c_score})')
        continue
    break

print()
if u_score > c_score:
     print(f'최종 결과: 사용자 승리 (점수 {u_score}:{c_score})')
else:
    print(f'최종 결과: 컴퓨터 승리 (점수 {u_score}:{c_score})') """