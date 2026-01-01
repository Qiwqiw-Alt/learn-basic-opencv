# Penggabungan dua gambar secara bersebelahan

import cv2
import numpy as np

citraA = cv2.imread('baboon.png')
citraB = cv2.imread('lena.png')
      
hasil = np.hstack((citraA, citraB))
     
# Tampilkan hasilnya
cv2.imshow('Hasil', hasil)

cv2.waitKey(0)        
                
                 
        
        
           
    