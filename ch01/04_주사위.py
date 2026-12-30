""" 챕터 01 실습 2 = 무작위와 시드"""  

import random

random.seed(5)

결과 = [random.randint(1,6) for _ in range(10)]
print('10번 굴림:', 결과)
print('6이 나온 회수:', 결과.count(6))