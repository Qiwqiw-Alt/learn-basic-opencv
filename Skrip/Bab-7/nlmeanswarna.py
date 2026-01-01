# Pengurangan derau menggunakan
#    fastNlMeansDenoisingColored()

import cv2
import numpy as np
import sys

citra = cv2.imread('simba2.png')
if citra is None:
    print('Berkas citra tak dapat dibaca')
    sys.exit()

terfilter = cv2.fastNlMeansDenoisingColored(
               citra, None, 30, 30)

hasil = np.hstack((citra, terfilter))

# Tampilkan citra asal dan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        