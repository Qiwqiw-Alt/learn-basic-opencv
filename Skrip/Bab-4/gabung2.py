# Penggabungan citra lena dan baboon

import cv2

lena = cv2.imread('lena.png')
baboon = cv2.imread('baboon.png')
hasil = cv2.add(baboon, lena)

cv2.imshow('Hasil', hasil)

cv2.waitKey(0)
