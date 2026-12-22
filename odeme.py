from sepet import sepet, fiyatlar

print("\n--- ALIŞVERİŞ FİŞİ ---")

toplam = 0

for i in range(len(urunler)):
    print(i + 1, urunler[i], fiyatlar[i], "TL")
    toplam += fiyatlar[i]

print("Toplam tutar:", toplam, "TL")

if toplam >= 1000:
    indirim = toplam * 0.20
elif toplam >= 500:
    indirim = toplam * 0.10
elif toplam >= 250:
    indirim = toplam * 0.05
else:
    indirim = 0

odenecek = toplam - indirim

print("İndirim tutarı:", indirim, "TL")
print("Ödenecek tutar:", odenecek, "TL")

while odenecek > 0:
    para = float(input("Verilen para: "))

    if para >= odenecek:
        print("Para üstü:", para - odenecek, "TL")
        print("Alışverişiniz tamamlandı.")
        break
    else:
        print("Yetersiz para!")
        print("Eksik tutar:", odenecek - para, "TL")
        print("Toplam ödemeyi tekrar giriniz.")
