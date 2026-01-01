# Contoh untuk menunjukkan efek bentuk kernel
#    pada transformasi erosi

import cv2
import numpy as np

citra = cv2.imread('struktur.png', 0)

kernelA = cv2.getStructuringElement(
             cv2.MORPH_RECT, (10, 10))
kernelB = cv2.getStructuringElement(
             cv2.MORPH_ELLIPSE, (10, 10))
kernelC = cv2.getStructuringElement(
             cv2.MORPH_CROSS, (10, 10))

erosiA = cv2.erode(citra, kernelA)
erosiB = cv2.erode(citra, kernelB)
erosiC = cv2.erode(citra, kernelC)

baris1 = np.hstack((citra, erosiA))
baris2 = np.hstack((erosiB, erosiC))

hasil = np.vstack((baris1, baris2))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        