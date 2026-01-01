# Ekualisasi histogram menggunakan CLAHE

import cv2
import numpy as np

citra = cv2.imread('gembala.png', 0)
clahe = cv2.createCLAHE(clipLimit = 12, 
                        tileGridSize = (16, 16))
ekual = clahe.apply(citra)                        
hasil = np.hstack((citra, ekual))
     
# Tampilkan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        
                