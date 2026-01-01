# Contoh transformasi dilasi pada 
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
             
dilasiA = cv2.dilate(citra, kernelA)
dilasiB = cv2.dilate(citra, kernelB)
dilasiC = cv2.dilate(citra, kernelC)

hasil = np.hstack((citra, dilasiA, 
                   dilasiB, dilasiC))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)           