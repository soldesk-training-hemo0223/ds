""" 챕터02 과제 - 변수, 자료형, 입력, 조건문
한빛시네마 매표기 """

age = int(input('나이를 입력하세요: ').strip())
time = int(input('상영 시각을 입력하세요: ').strip())
morning_discount = 0.2
morning_price = 0
basic_price = 0
category = 0
0 <= time <= 24

if 0 <= age and age <= 6:
    basic_price = 0
    category = '영유아'
elif 7<= age and age <= 12:
    basic_price = 7000
    category = '어린이'
elif 13<= age and age <= 18:
    basic_price = 9000
    category = '청소년'
elif 19<= age and age <= 64:
    basic_price = 12000
    category = '일반'
elif 65<= age and age <= 120:
    basic_price = 6000
    category = '경로'

if 0 <= time and time <= 9:
    morning_price = int(basic_price*morning_discount)
""" 할인율 적용 계산 방법: 구글링 """

if 120 < age or age < 0:
    print('나이 입력이 잘못되었습니다')
elif 25 < time or time < 0:
    print('시간 입력이 잘못됐습니다')

else:
    print()
    print('==============================')
    print('한빛시네마 입장권')
    print('------------------------------')
    print(f'관람객 : {category} ({age}세)')
    print(f'상영 시각 : {time}시')
    print(f'기본 요금 : {basic_price}원')
    if morning_price > 0:
        print(f'조조 할인 : -{morning_price}원')
    print('------------------------------')
    print(f'결제 금액 : {basic_price - morning_price}원')
    """ 
    print(f'결제 금액 : ), basic_price - morning_price, ('원')
    정수연산결과, 소수점이 존재한다. 한국 영화관에서는 소수점 금액이 나올 일이 희박하므로 전자로 계산하는 것이 보기 편하다
    """
    print('==============================')
    print()