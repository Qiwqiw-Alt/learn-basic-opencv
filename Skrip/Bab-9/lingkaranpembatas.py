# Lingkaran pembatas

import cv2
import numpy as np
   
# Baca citra biner 
citra = cv2.imread("guppi-5.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

# Peroleh lingkaran pembatas  
(x, y), radius = cv2.minEnclosingCircle(kontur[0])

pusat = (int(x), int(y))
radius = int(radius)
cv2.circle(citraBerwarna, pusat, 
           radius, 
           (255, 255, 0), 2)
              
# Tampilkan hasilnya
cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey()