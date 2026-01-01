# Ekualisasi histogram

import cv2
import numpy as np

citra = cv2.imread('gembala.png', 0)
ekual = cv2.equalizeHist(citra)      
hasil = np.hstack((citra, ekual))
     
# Tampilkan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        
                
                 
        
        
           
    