## 문제 3

# 증상: 25 를 입력해도 "스물다섯" 이 출력되지 않는다.
값 = input("나이: ")
if 값 == 25:
    print("스물다섯")
else:
    print("스물다섯이 아님 — 입력값:", repr(값), type(값).__name__)


### 답안

값 = int(input("나이: "))
if 값 == 25:
    print("스물다섯")
else:
    print("스물다섯이 아님 — 입력값:", repr(값), type(값).__name__)

"""input은 str을 받는다.
int(input("나이: ")) 로 수정해서 해결. """