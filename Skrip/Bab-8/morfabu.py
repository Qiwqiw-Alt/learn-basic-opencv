# Contoh transformasi erosi pada 
#    citra berskala keabu-abuan

import cv2
import numpy as np

citra = cv2.imread('simba.png', 0)

kernelA = cv2.getStructuringElement(
             cv2.MORPH_RECT, (3, 3))
kernelB = cv2.getStructuringElement(
             cv2.MORPH_RECT, (5, 5))
kernelC = cv2.getStructuringElement(
             cv2.MORPH_RECT, (7, 7))
             
erosiA = cv2.erode(citra, kernelA)
erosiB = cv2.erode(citra, kernelB)
erosiC = cv2.erode(citra, kernelC)

hasil = np.hstack((citra, erosiA, 
                   erosiB, erosiC))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)           