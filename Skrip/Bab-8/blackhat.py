# Contoh untuk memperlihatkan
#    transformasi black-hat

import cv2
import numpy as np

citra = cv2.imread('daun_gray.png', 0)

# Konversi ke biner
ambang, citra =  cv2.threshold(citra, 
                    160 , 255, cv2.THRESH_BINARY)

# Balik warna
citra = 255 - citra

kernel = cv2.getStructuringElement(
             cv2.MORPH_RECT, (7, 7))
             
penutupan = cv2.cv2.morphologyEx(citra, 
                                 cv2.MORPH_CLOSE, 
                                 kernel)
             
blackhat = cv2.cv2.morphologyEx(citra, 
                                cv2.MORPH_BLACKHAT, 
                                kernel)

hasil = np.hstack((citra, penutupan, blackhat))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        