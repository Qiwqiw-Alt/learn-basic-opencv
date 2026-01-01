# Penggunaan while bersarang
#    untuk menyusun segitiga bintang

nilai = input('Tinggi segitiga = ')
tinggi = int(nilai)

baris = 1
while baris <= tinggi:
   kolom = 1;
   while kolom <= baris:
      print('*', end = '')
      kolom = kolom + 1
   
   #Pindah baris
   print()

   baris = baris + 1
 
