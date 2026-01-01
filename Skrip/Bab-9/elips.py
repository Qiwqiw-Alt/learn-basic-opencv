# Elips untuk objek

import cv2
import numpy as np
   
# Baca citra biner 
citra = cv2.imread("guppi-5.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

# Peroleh elips  
elips = cv2.fitEllipse(kontur[0])
cv2.ellipse(citraBerwarna, elips, 
           (255, 255, 0), 2)
              
# Tampilkan hasilnya
cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey()