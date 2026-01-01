# Contoh transformasi top-hat

import cv2
import numpy as np

citra = cv2.imread('rice.png', 0)

kernel = cv2.getStructuringElement(
             cv2.MORPH_RECT, (9, 9))

tophat = cv2.morphologyEx(citra, cv2.MORPH_TOPHAT, 
                          kernel)
pembukaan = cv2.morphologyEx(citra, cv2.MORPH_OPEN, 
                             kernel)
      
hasil = np.hstack((citra, pembukaan, tophat))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        