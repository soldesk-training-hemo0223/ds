
이름 = "철수"
print("이름: " + 이름)
print("나이: " + '27')


이름 = "철수"
print(f"이름: {이름}")

값 = int(input("나이: "))
if 값 == 25:
    print("스물다섯")
else:
    print("스물다섯이 아님 — 입력값:", repr(값), type(값).__name__)

답 = input("동의 여부: ")
if 답 == "예" or 답 == "네":
    print("동의로 처리")
else:
    print("거절로 처리")