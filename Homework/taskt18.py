# 18. import random qilib, 0 dan 1 gacha tasodifiy son (uniform) oling va uni 100 ga ko‘paytirib chiqaring. Output (misol):Tasodifiy son: 0.56 Ko‘paygan: 56.0
from random import uniform
random_number = uniform(0,1)
print(
    "Tasodifiy son:",round(random_number,2),
    "Ko‘paygan:" ,round(random_number * 100,2)
)