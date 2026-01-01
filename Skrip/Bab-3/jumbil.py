# Contoh penggunaan pass

infoMobil = ["Avanza", 2018, "Biru", 1300, 5]
jumlah = 0

for nilai in infoMobil:
    try:
        bilangan = int(nilai)
        jumlah = jumlah + 1
    except ValueError:
        pass

print("Jumlah elemen berupa bilangan:", jumlah)
