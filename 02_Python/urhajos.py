print('3.feladat')

class Urhajos():
    def __init__(self,nev,orszag,nem,szulev,urido):
        self.nev = nev
        self.orszag = orszag
        self.nem = nem
        self.szulev = szulev
        self.urido = urido


urhajosok = []
with open('02_Python/urhajos.txt', 'r', encoding='utf-8') as forrasfajl:  #ITT FONTOS H FORDITOTT ZAROJEL
    next(forrasfajl)
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        urhajos = Urhajos(str(adatok[0]), str(adatok[1]), str(adatok[2]), int(adatok[3]), int(adatok[4]) )   #valtozo = ClassNev(adatok felsorolása)
        urhajosok.append(urhajos)



print('\n3.4.feladat\n')

print(f'Az állományban {len(urhajosok)} űrhajós adatai találhatók.')

print('\n3.5.feladat\n')

for urhajos in urhajosok:
    if urhajos.orszag == 'ITA':
        print('Az űrhajósok között van olasz származású.')
        break


print('\n3.6.feladat\n')

noi_urhajosok_szama = 0

noi_urhajosok_urido = 0

for urhajos in urhajosok:
    if urhajos.nem == 'N':
        noi_urhajosok_urido += urhajos.urido
        noi_urhajosok_szama += 1

print(f'A női űrhajósok átlagosan {round((noi_urhajosok_urido / noi_urhajosok_szama),2)} napot töltöttek az űrben.')

print('\n3.7.feladat\n')

legfiatalabb_urhajos_szulev = 0

for urhajos in urhajosok:
    if urhajos.szulev > legfiatalabb_urhajos_szulev:
        legfiatalabb_urhajos_szulev = urhajos.szulev   # SZINTUGY FONTOS HOGY ELOSZOR AZ AMIT MEGAKAROK VÁLTOZTATNI ÉS AZTÁN SZIMPLA = ÉS AZTÁN AMIRE

print(legfiatalabb_urhajos_szulev)

for urhajos in urhajosok:
    if urhajos.szulev == legfiatalabb_urhajos_szulev:
        print(f'Neve: {urhajos.nev}')
        print(f'Országa: {urhajos.orszag}')
        print(f'Neme: {urhajos.nem}')
        print(f'Születési éve: {urhajos.szulev}')
        print(f'Űrben töltött idő: {urhajos.urido}')
        break