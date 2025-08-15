# 30. Foydalanuvchidan son kiriting (int). pow() yordamida kvadrat ildizini va math.sqrt() yordamida ham ildizini hisoblab, ikkala natijani taqqoslab chiqaring. Output:
from math import sqrt
user_num = input("Son kiriting:")
print(
    "pow() natija:", pow(int(user_num),0.5) ,
    "sqrt() natija:", sqrt(int(user_num)) 
)
