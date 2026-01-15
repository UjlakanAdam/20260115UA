"""
1. olvasd be1.txt tartalmát
figyelj arra, hogy az első sor is fontos! k ávltozó értékét innen kell kiolvasni! mi splittelni az első sort? space

szekvencia_lista - idea kerüljenek a tisztított adatok (strip())

2.dictuinary-ban foghjuk tárolni az egyes szekvenciákat és a hozzájuk tartozó darabszámot. Ezt a beolvasás során létre fogjuk hozni. (szotar)

3. szótár alapján megkeressük a legnagyobb értéket és a hozzátartozó sorozatot

4. kiírjuk fájlba
"""
import fuggvenyek

k,szl=fuggvenyek.beolvas()
szotar=fuggvenyek.szotar_eloallitas(k, szl)

print(szotar)

max_ertek, max_hely=fuggvenyek.maxkereses(szotar)
print(max_ertek, max_hely)

fuggvenyek.kiir(max_ertek, max_hely)


"""végigmegyünk a szl listán
minden elemnél megnézzük, hogy az szerepel már a szótárban?
ha szerepel a szótárban akkor megnöveljük a szótárban lévő értéket, 
ha nem szerepela szótárban, akkor hozzáadjuk a kulcs:1"""

"""
feltételezem a 
max_ertek=0
max_hely=""
végigmegyek a szótáron for kulcs in szotar
megnézem, hogy az aktuális szótárkulcshoz tartozó érték az 
nagyobb-e mint az eddigi max_ertek,
ha nagyobb akkor eltárolom a max_ertek és max_hely -et"""


def kiir():
    f=open("kiir.txt", "w", encoding="utf-8")
    f.write(f"{max_ertek}\n{max_hely}")
    f.close()

