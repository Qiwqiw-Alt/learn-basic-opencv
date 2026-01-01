# Contoh untuk melihat efek
#    pengubahan nilai argumen

def ubah(bunga):
    bunga = 'Melati'

    print('Isi bunga di ubah():', bunga)
    return(bunga)

# Bagian utama
bunga = 'Mawar'

print('Isi bunga semula  :', bunga)
ubah(bunga)
print('Isi bunga sekarang:', bunga)

