# Contoh penentuan bilangan bilangan
#    positif, negatif, atau nol
#    menggunakan if-elif 

nilai = input('Bilangan bulat = ')
bilangan = int(nilai)

if bilangan == 0:
   keterangan = 'NOL'
elif bilangan > 0:
   keterangan = 'POSITIF'
else:
   keterangan = 'NEGATIF'

print(bilangan, '->', keterangan)
    