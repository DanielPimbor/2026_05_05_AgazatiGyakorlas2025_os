print('1.feladat')

import math

vendegek_szama = int(input('Vendégek száma: '))
tojasok_raktarban = int(input('Raktáron lévő tojások: '))

kello_tojasok = math.ceil((vendegek_szama * 3) * 1.1)

print(f'Ennyi vendéghez {kello_tojasok} tojásra van szükség.')

if kello_tojasok >= tojasok_raktarban:
    print(f'Kell még {kello_tojasok - tojasok_raktarban} tojást vásárolni.')
else:
    print(f'Nem kell több tojást vásárolni.')