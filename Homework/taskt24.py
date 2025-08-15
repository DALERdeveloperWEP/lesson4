# 24. Foydalanuvchidan bir butun son kiriting. random.randint(1, kiritilgan_son) orqali tasodifiy son oling. Output (misol):
from random  import randint
kiritilgan_son = input("Son kiriting:")
print(
    "Son kiriting:", kiritilgan_son ,
    "Tasodifiy son:", randint(1,int(kiritilgan_son))
)