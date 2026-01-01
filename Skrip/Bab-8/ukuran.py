# Contoh untuk menunjukkan efek  dilate()
#    dengan dua ukuran kernel yang berbeda

import cv2
import numpy as np

citra = cv2.imread('bravo.png', 0)

# Konversi ke biner
ambang, biner =  cv2.threshold(citra, 
                    128, 255, cv2.THRESH_BINARY)

kernelA = cv2.getStructuringElement(
             cv2.MORPH_RECT, (4, 4))
kernelB = cv2.getStructuringElement(
             cv2.MORPH_RECT, (7, 7))

dilasiA = cv2.dilate(biner, kernelA)
dilasiB = cv2.dilate(biner, kernelB)

baris1 = np.hstack((citra, biner))
baris2 = np.hstack((dilasiA, dilasiB))

hasil = np.vstack((baris1, baris2))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        