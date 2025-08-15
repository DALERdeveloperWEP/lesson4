# 16. text nomli variablega "78" qiymat bering. Uni int tipiga o‘tkazib, ustiga tasodifiy son (randint(1, 10)) qo‘shing. Output (misol):Birinchi son: 78 Qo‘shilgan son: 5 Natija: 83
from random import randint
text = "78"
random_number = randint(1,10)
print(
    "Birinchi son:", int(text) ,
    "Qo‘shilgan son:", random_number ,
    "Natija:", int(text) + random_number
)