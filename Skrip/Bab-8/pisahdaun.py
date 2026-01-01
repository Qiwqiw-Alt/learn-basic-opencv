# Contoh untuk menunjukkan efek erode()
#    untuk memisahkan sejumlah daun
#    yang bersinggungan

import cv2
import numpy as np

citra = cv2.imread('dedaunan.png', 0)

# Konversi ke biner
ambang, biner =  cv2.threshold(citra, 
                    30, 255, cv2.THRESH_BINARY)

kernelA = cv2.getStructuringElement(
             cv2.MORPH_RECT, (4, 4))
kernelB = cv2.getStructuringElement(
             cv2.MORPH_RECT, (6, 6))

erosiA = cv2.erode(biner, kernelA)
erosiB = cv2.erode(biner, kernelB)

baris1 = np.hstack((citra, biner))
baris2 = np.hstack((erosiA, erosiB))

hasil = np.vstack((baris1, baris2))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        