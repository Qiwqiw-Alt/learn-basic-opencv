# Contoh untuk melihat efek
#    pengubahan nilai argumen

def ubah(bunga):
    bunga[1] = 'Kana'

    print('Isi bunga di ubah():', bunga)
    return(bunga)

# Bagian utama
bunga = ['Melati', 'Mawar', 'Kenanga']

print('Isi bunga semula  :', bunga)
ubah(bunga)
print('Isi bunga sekarang:', bunga)

