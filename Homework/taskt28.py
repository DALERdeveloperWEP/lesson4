# 28. Foydalanuvchidan son kiriting (int). random.randint(1, 100) orqali tasodifiy son yarating va foydalanuvchi kiritgan songa qo‘shing. Output (misol):
from random import randint
user_number = input("Son kiriting:")
random_number = randint(1,int(user_number))
print(
    "Tasodifiy son:", random_number,
    "Natija:" ,int(user_number) + random_number
)