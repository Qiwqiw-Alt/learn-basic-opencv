# Penentuan genap dan ganjil 

nilai = input('Bilangan bulat = ')
bilangan = int(nilai)

keterangan = 'GANJIL'
if bilangan % 2 == 0:
   keterangan = 'GENAP'
   
print(bilangan, 'adalah bilangan', keterangan)


