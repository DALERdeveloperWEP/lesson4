# 15. a va b nomli variablelarga tasodifiy butun sonlar (randint(1, 5)) bering. pow() bilan a ning b-darajasini toping. Output (misol):a: 3 b: 4 Natija: 81
from random import randint
a = randint(1,5)
b = randint(1,5)
print(
    "a:", a,
    "b:", b,
    "Natija:", pow(a,b)
)
