# Contoh transformasi hit-or-miss
#    melibatkan "don't care"

import cv2
import numpy as np
   
kernelA = np.array((
         [ 0,  0,  0],
         [ 1,  1,  0],
         [-1,  1,  0]), dtype = "int")
         
kernelB = np.array((
         [ 0,  0, -1],
         [ 1,  1,  0],
         [ 1,  1,  0]), dtype = "int")

# Baca citra biner kunci.png
citra = cv2.imread("kunci.png", 0)

# Menggunakan kernelA
hasilA = cv2.morphologyEx(citra, 
                 cv2.MORPH_HITMISS, kernelA)

# Menggunakan kernelB
hasilB = cv2.morphologyEx(citra, 
                 cv2.MORPH_HITMISS, kernelB)

# Tampilkan hasilnya
hasil = np.hstack((citra, hasilA, hasilB))    
cv2.imshow("Hasil", hasil)
cv2.waitKey()