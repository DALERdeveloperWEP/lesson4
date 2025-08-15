# 12. import random qilib, 1 dan 50 gacha 3 ta tasodifiy son oling (randint) va ularning yig‘indisini chiqaring. Output (misol): Sonlar: 12, 7, 25 Yig‘indi: 44
from random import randint
num1 = randint(1,50)
num2 = randint(1,50)
num3 = randint(1,50)
print(
    "Sonlar:", num1, num2, num3,
    "Yig‘indi:", num1 + num2 + num3
)
