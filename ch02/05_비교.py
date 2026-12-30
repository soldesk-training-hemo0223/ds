""" 챕터 02 - 비교와 논리 """

점수 = 75
출석 = 18

점수 = int(input('점수: '))
출석 = int(input('출석: '))

print(점수)
print(출석)

print(점수 >= 60)
print(점수 == 75)
print(점수 != 75)
print(60 <= 점수 < 90)

print()
print(점수 >= 60 and 출석 >= 20)
print(점수 >= 60 or 출석 >= 20)
print(not (점수 >= 60))

print()
결과 = 점수 >= 60 
print('결과 = ', 결과, ".자료형 =", type(결과).__name__)