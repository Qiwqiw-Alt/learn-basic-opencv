# Perimeter

import cv2
   
# Baca citra biner 
citra = cv2.imread("guppi-5.png", 0)

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

# Peroleh perimeter
keliling = cv2.arcLength(kontur[0], True)

print("Keliling = ", keliling)