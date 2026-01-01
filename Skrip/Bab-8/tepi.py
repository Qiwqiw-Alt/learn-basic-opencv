# Contoh penggunaan erode()
#    untuk mendapatkan tepi objek

import cv2
import numpy as np

citra = cv2.imread('bentuk.png', 0)

kernel = cv2.getStructuringElement(
             cv2.MORPH_RECT, (3, 3))
erosi = cv2.erode(citra, kernel)
tepi = citra - erosi

hasil = np.hstack((citra, tepi))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        