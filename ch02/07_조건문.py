""" 챕터 02 - if elif else """

score = int(input('점수: '))

if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
else:
    grade = 'F'

print(f'{score}점 -> {grade}')

if score >= 90:
    print('우수상')
print('판정 끝')