# Contoh pembengkokan citra
#   secara vertikal

import cv2
import numpy as np
import math

citra = cv2.imread('taipei101.png')
jumBaris, jumKolom = citra.shape[:2]

matriksA = np.float32([[1, 0.1, 0], 
                       [0.25, 1, 0]])

hasil = cv2.warpAffine(citra, matriksA,
                (jumKolom, jumBaris))

gab = np.hstack((citra, hasil))
cv2.imshow('Hasil pembengkokan', gab)
cv2.waitKey(0)