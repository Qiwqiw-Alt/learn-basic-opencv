# Pengurangan derau pada citra menggunakan
#    filter median

import cv2
import numpy as np
import sys

citra = cv2.imread('simbagdm.png', 0)
if citra is None:
    print('Berkas citra tak dapat dibaca')
    sys.exit()

terfilter = cv2.medianBlur(citra, 5)

hasil = np.hstack((citra, terfilter))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        