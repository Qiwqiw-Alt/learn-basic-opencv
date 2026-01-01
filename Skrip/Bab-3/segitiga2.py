# Penggunaan while  bersarang
#    untuk menyusun segitiga bintang

nilai = input('Tinggi segitiga = ')
tinggi = int(nilai)

baris = 1
while baris <= tinggi:
    # Tampilkan sebanyak baris - 1 spasi
    pencacah = 1;
    while pencacah <= baris - 1:
       print(chr(32), end = '')
       pencacah = pencacah + 1

    # Tampilkan 2 x (tinggi - baris) + 1 tanda *
    pencacah = 1;
    while pencacah <= 2 * (tinggi - baris) + 1:
       print('*', end = '')
       pencacah = pencacah + 1

    #Pindah baris
    print()

    baris = baris + 1
