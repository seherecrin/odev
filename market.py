fiyatlar = []

while True:
    fiyat = int(input("Urun fiyati (bitirmek icin 0): "))
    if fiyat == 0:
        break
    fiyatlar.append(fiyat)

indirimli = []
en_yuksek = 0

for f in fiyatlar:
    if f > en_yuksek:
        en_yuksek = f
    if f >= 100:
        indirimli.append(f - 20)
    else:
        indirimli.append(f)

print("Ilk fiyatlar:", fiyatlar)
print("Guncel fiyatlar:", indirimli)
print("En yuksek fiyat:", en_yuksek)