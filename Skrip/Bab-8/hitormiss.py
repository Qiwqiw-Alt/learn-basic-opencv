# Contoh transformasi hit-or-miss

import cv2
import numpy as np

citra = np.array((
   [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
   [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0],
   [1, 0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0],
   [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 1],
   [0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1],
   [0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1],
   [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]), 
   dtype = "uint8")
   
kernel = np.array((
        [1, 0, 0, 0],
        [1, 0, 0, 1],
        [1, 1, 1, 1],
        [0, 0, 0, 1],
        [0, 0, 0, 1]), dtype = "uint8")

e1 = cv2.erode(citra, kernel)
e2 = cv2.erode(1 - citra, 1 - kernel)

hasil = e1 & e2

# Tampilkan hasilnya
print(e1)
print(e2)
print(hasil)
    