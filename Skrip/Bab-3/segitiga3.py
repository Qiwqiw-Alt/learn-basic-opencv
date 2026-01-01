# Penggunaan while  bersarang
#    untuk menyusun segitiga bintang
#    Versi 2

nilai = input('Tinggi segitiga = ')
tinggi = int(nilai)


baris = 1;
while baris <= tinggi: 
   # Tampilkan sebanyak baris - 1 spasi
   print(chr(32) * (baris - 1), end = '')
    
   # Tampilkan 2 x (tinggi - baris) + 1 tanda *
   print('*' * (2 * (tinggi - baris) + 1))

   baris = baris + 1
