# 11. radius nomli variablega tasodifiy son (randint(1, 10)) bering. Aylana yuzini hisoblang (pi*r^2). Output (misol):Radius: 4 Yuzi: 50.24
from random import randint
from math import pi
radius = randint(1,10)
print(
    "Radius:", radius ,
    "Yuzi:", round(pi * radius * radius ,2)
)
