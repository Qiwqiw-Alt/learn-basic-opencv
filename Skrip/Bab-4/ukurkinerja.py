# Pengukuran kinerja dua proses untuk
#    melakukan inversi citra

import cv2
import numpy as np

citra = cv2.imread('lena.bmp', cv2.IMREAD_GRAYSCALE)

# Proses 1
awal = cv2.getTickCount()

jumBaris = citra.shape[0]
jumKolom = citra.shape[1]
hasil = np.zeros((jumBaris, jumKolom), np.uint8)
        
for brs in range(jumBaris):
    for kol in range(jumKolom):
        hasil[brs, kol] = 255 - citra[brs, kol]            
    
akhir = cv2.getTickCount()    
selangWaktu = (akhir - awal) / cv2.getTickFrequency()
print('Waktu untuk Proses 1:', selangWaktu, 'detik')

# Proses 2
awal = cv2.getTickCount()

hasil = 255 - citra

akhir = cv2.getTickCount()    
selangWaktu = (akhir - awal) / cv2.getTickFrequency()
print('Waktu untuk Proses 2:', selangWaktu, 'detik')

