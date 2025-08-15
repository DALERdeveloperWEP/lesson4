# 19. son nomli variablega tasodifiy butun son (randint(1, 20)) bering. Uning kub ildizini pow(son, 1/3) yordamida toping. Output (misol):
from random import randint
son = randint(1,20)
print(
    "Son:", son ,
    "Kub ildiz:",round(pow(son, 1/3),2)
)