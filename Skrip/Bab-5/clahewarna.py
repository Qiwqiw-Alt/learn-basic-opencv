# Ekualisasi histogram menggunakan CLAHE
#    untuk citra berwarna

import cv2
import numpy as np

citra = cv2.imread('taipei101.png')
lab = cv2.cvtColor(citra, cv2.COLOR_BGR2LAB)

kanalLAB = cv2.split(lab)

clahe = cv2.createCLAHE(clipLimit = 2.0, 
                        tileGridSize = (8, 8))

kanalLAB[0] = clahe.apply(kanalLAB[0])

lab = cv2.merge(kanalLAB)

bgr = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

hasil = np.hstack((citra, bgr))

# Tampilkan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        
                
                