# Penggabungan citra Spaceman-colour dengan goldhill.png

import cv2
import numpy as np

# Buat citra berwarna hitam
citra = np.zeros((512, 512, 3), np.uint8)

spaceman = cv2.imread('Spaceman-colour.png', -1)
jumBaris = spaceman.shape[0]
jumKolom = spaceman.shape[1]

citra[0:jumBaris, 0:jumKolom, :] = spaceman[:, :, 0:3]

goldhill = cv2.imread('goldhill.png')
hasil = cv2.add(goldhill, citra)

cv2.imshow('Hasil', hasil)

cv2.waitKey(0)
