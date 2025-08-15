# 25. Foydalanuvchidan ikkita son kiriting (float). uniform(a, b) orqali shu oraliqda tasodifiy o‘nlik son chiqaring. Output (misol):
from random import uniform
number_one = input("Birinchi son:")
number_two = input("Ikkinchi son:")
print(
    "Birinchi son:", float(number_one),
    "Ikkinchi son:", float(number_two),
    "Tasodifiy son:", round(uniform(float(number_one),float(number_two)),2)
)