# Contoh transformasi hit-or-miss
#    untuk mendapatkan tepi kunci
#    dari sisi kiri dan sisi bawah

import cv2
import numpy as np
   
kernelA = np.array((
         [0, 1, 1],
         [0, 1, 1],
         [0, 1, 1]), dtype = "uint8")
         
kernelB = np.array((
         [0, 0, 0],
         [1, 1, 1],
         [1, 1, 1]), dtype = "uint8")

# Baca citra biner kunci.png
citraAsal = cv2.imread("kunci.png", 0)

# Atur supaya nilai piksel berupa 0 atau 1
citra = citraAsal // 255

# Menggunakan kernelA
e1 = cv2.erode(citra, kernelA)
e2 = cv2.erode(1 - citra, 1 - kernelA)

hasilA = (e1 & e2) * 255

# Menggunakan kernelB
e1 = cv2.erode(citra, kernelB)
e2 = cv2.erode(1 - citra, 1 - kernelB)

hasilB = (e1 & e2) * 255

# Tampilkan hasilnya
hasil = np.hstack((citraAsal, hasilA, hasilB))    
cv2.imshow("Hasil", hasil)
cv2.waitKey()