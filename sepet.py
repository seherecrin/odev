urunler = []
fiyatlar = []

while True:
    print("\n--- MARKET SEPETİ ---")
    print("1- Ürün ekle")
    print("2- Ürün sil")
    print("3- Alışverişi bitir")

    secim = input("Seçiminiz: ")

    if secim == "1":
        urun = input("Ürün adı: ")
        fiyat = float(input("Ürün fiyatı: "))

        if fiyat > 0:
            urunler.append(urun)
            fiyatlar.append(fiyat)
            print("Ürün sepete eklendi.")
        else:
            print("Geçersiz fiyat!")

    elif secim == "2":
        if len(urunler) == 0:
            print("Sepetiniz boş.")
        else:
            for i in range(len(urunler)):
                print(i + 1, urunler[i], fiyatlar[i], "TL")

            sil = int(input("Silinecek ürünün numarası: "))

            if 1 <= sil <= len(urunler):
                urunler.pop(sil - 1)
                fiyatlar.pop(sil - 1)
                print("Ürün silindi.")
            else:
                print("Geçersiz ürün numarası!")

    elif secim == "3":
        break

    else:
        print("Geçersiz seçim!")
