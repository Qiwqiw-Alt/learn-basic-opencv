# Contoh penggunaan erode()
#    untuk mendapatkan tepi 
#    pada citra lena.png

import cv2
import numpy as np

citra = cv2.imread('lena.png', 0)

# Konversi ke biner
ambang, citra =  cv2.threshold(citra, 
                    128, 255, cv2.THRESH_BINARY)

kernel = cv2.getStructuringElement(
             cv2.MORPH_RECT, (3, 3))
erosi = cv2.erode(citra, kernel)
tepi = citra - erosi

hasil = np.hstack((citra, tepi))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        