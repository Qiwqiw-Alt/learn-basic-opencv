# Contoh pembacaan argumen baris perintah
#    Versi 2

import sys

if len(sys.argv) == 1:
    print('Tidak ada argumen baris perintah')
else:
    jumArgumen = len(sys.argv)
    print('Argumen:')
    for indeks in range(1, jumArgumen):
        print(indeks, '. ', sys.argv[indeks], sep = '')    
    
        