# Contoh untuk menunjukkan efek ukuran kernel
#    pada transformasi erosi dan pembukaan

import cv2
import numpy as np

citra = cv2.imread('struktur.png', 0)

kernelA = cv2.getStructuringElement(
             cv2.MORPH_ELLIPSE, (10, 10))
kernelB = cv2.getStructuringElement(
             cv2.MORPH_ELLIPSE, (12, 12))

erosi = cv2.erode(citra, kernelA)
pembukaanA = cv2.morphologyEx(citra, cv2.MORPH_OPEN, kernelA)
pembukaanB = cv2.morphologyEx(citra, cv2.MORPH_OPEN, kernelB)

baris1 = np.hstack((citra, erosi))
baris2 = np.hstack((pembukaanA, pembukaanB))

hasil = np.vstack((baris1, baris2))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        