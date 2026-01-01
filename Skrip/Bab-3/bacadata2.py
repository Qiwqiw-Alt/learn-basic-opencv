# Pembacaan data berkas teks
#    Versi 2

import sys

if len(sys.argv) == 1:
    print('Masukkan nama berkas yang ingin dibaca')
else:    
    berkas = sys.argv[1]
    
    try:
        pegangan = open(berkas, 'r')
        konten = pegangan.read()
        print('Isi berkas:')
        print(konten)
    except:
        pass    
    finally:
        print('Operasi pembacaan berkas telah berakhir')
  
    print('****')       
 