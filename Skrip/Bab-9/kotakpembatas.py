# Kotak pembatas

import cv2
import numpy as np
   
# Baca citra biner 
citra = cv2.imread("guppi-5.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

# Peroleh kotak pembatas langsung  
x, y, lebar, tinggi = cv2.boundingRect(kontur[0])

# Gambar kotak pembatas
cv2.rectangle(citraBerwarna, (x, y), 
              (x + lebar, y + tinggi), 
              (255, 255, 0), 2)
              
# Peroleh kotak pembatas terputar  
persegiPanjang = cv2.minAreaRect(kontur[0])
kotak = cv2.boxPoints(persegiPanjang)
kotak = np.int32(kotak)
cv2.drawContours(citraBerwarna,[kotak], 0, 
                (128, 128, 128), 2)
 
# Tampilkan hasilnya
cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey()