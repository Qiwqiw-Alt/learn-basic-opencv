# Titik massa

import cv2
   
# Baca citra biner huruf_bin.png
citra = cv2.imread("huruf_bin.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
   
# Visualisasi titik massa
for k in kontur:
    mom = cv2.moments(k)
    
    # Hitung titik massa
    x = int(mom["m10"] / mom["m00"])
    y = int(mom["m01"] / mom["m00"])
    
    cv2.circle(citraBerwarna, (x, y), 3, (255, 255, 0), -1)
    
# Tampilkan hasilnya
cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey()