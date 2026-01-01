# Convex hull

import cv2
   
# Baca citra biner huruf_bin.png
citra = cv2.imread("guppi-5.png", 0)

citraBerwarna = cv2.merge((citra, citra,citra))

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
   
# Peroleh convex hull
convex = cv2.convexHull(kontur[0])   

# Tampilkan convex hull   
cv2.drawContours(citraBerwarna, [convex], -1, 
                 (255, 255, 0), 2)

# Tampilkan hasilnya
cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey()