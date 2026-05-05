print('2. feladat')

import random

def kozte(a,b,c):
    if a >= b and a <= c or a >= c and a <= b:
        return True
    else:
        return False

dobasok_amik_true = []

for _ in range(150):
    i = random.randint(1,12)
    if kozte(i,4,8) == True:
        dobasok_amik_true.append(i)


print(f'A 150 dobásból {len(dobasok_amik_true)} esett 4 és 8 közé.')
print(f'Ez az összes dobás {round(((len(dobasok_amik_true) / 150) * 100),2)}%-a.')