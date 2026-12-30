""" 챕터 02 - input의 반환값 """

값 = input("나이: ")
print("입력값:", repr(값))
print('자료형:', type(값).__name__)
print('길이:', len(값))
print()
print('문자열로 더한 결과:', 값 + '1')
print('정수로 더한 결과:', int(값) + 1)