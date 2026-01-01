# Pengaturan warna kontur

import cv2
import numpy as np
   
# Baca citra biner huruf_bin.png
citra = cv2.imread("huruf_bin.png", 0)

# Bentuk citra berwarna dengan latar belakang hitam
jumBaris = citra.shape[0]
jumKolom = citra.shape[1]
citraKontur = np.zeros((jumBaris, jumKolom, 3), 
                       np.uint8)

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
   
# Tambahkan kontur dengan warna berlainan
warna = [(230, 216, 173), (255, 255, 255),
         (255, 255, 0), (255, 0, 255),
         (0, 255, 255)]
         
for indeks in range(len(kontur)):
    cv2.drawContours(citraKontur, kontur, indeks, 
                 warna[indeks % 5], 2)

# Tampilkan hasilnya
citraRGB = cv2.merge((citra, citra, citra))
hasil = np.hstack((citraRGB, citraKontur))    
cv2.imshow("Hasil", hasil)
cv2.waitKey()