# 27. Foydalanuvchidan radius kiriting (float). Aylananing uzunligi va yuzini hisoblang. Output:
from math import pi
radius = input("Radius kiriting:")
print(
    "Uzunlik:", round(2*pi*float(radius),1),
    "Yuzi:", round(pi*pow(float(radius),2),1)
)