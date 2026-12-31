## 문제 1

# 증상: 첫 줄은 출력되고, 둘째 줄에서 오류가 발생한다.
이름 = "철수"
print("이름: " + 이름)
print("나이: " + 27)


# 답안

이름 = "철수"
print("이름: " + 이름)
print("나이: " + '27')

""" TypeError: can only concatenate str (not "int") to str
print는 int를 읽지 못한다. 따옴표로 감싸서 해결. """