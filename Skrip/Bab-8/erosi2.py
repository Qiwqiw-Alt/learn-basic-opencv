# Contoh penggunaan erode()
#    dengan melibatkan iterations

import cv2
import numpy as np

citra = cv2.imread('tulisan.png', 0)

kernel = cv2.getStructuringElement(
             cv2.MORPH_RECT, (3, 3))
dilasi = cv2.dilate(citra, kernel, iterations = 3)
erosi = cv2.erode(dilasi, kernel, iterations = 3)

hasil = np.hstack((dilasi, erosi))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        