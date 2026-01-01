# Contoh untuk melihat efek
#    pengubahan variabel global

def gantiMobil():
    global mobil
    mobil = 'Honda Jazz'

    print('Isi mobil di gantiMobil(): ', mobil)
    
# Bagian utama
mobil = 'Toyota Avanza'

print('Isi mobil semula  :', mobil)

gantiMobil()
print('Isi mobil sekarang:', mobil)
