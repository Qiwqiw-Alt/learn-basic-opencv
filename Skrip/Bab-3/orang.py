# Contoh kelas dengan konstruktor

# Definisi kelas
class Orang:
    def __init__(self, nama, usia): 
        self.nama = nama
        self.usia = usia
        
    def info(self):
        print('==========================');
        print('Nama:', self.nama)    
        print('Usia:', self.usia)
        
# Bagian utama
pemrogram = Orang('Karyadi', 23)
staffHRD = Orang('Sinta', 19)

pemrogram.info()
staffHRD.info()
