# Contoh konversi dari GBR ke CIELUV

import cv2

citra = cv2.imread('baboon.png')
if not citra is None:
    # Konversi ke CIELUV
    luv = cv2.cvtColor(citra, cv2.COLOR_BGR2Luv)
    
    print("Informasi untuk piksel di pojok kiri-atas:")
    print("L = ", luv[0, 0, 0])
    print("a = ", luv[0, 0, 1])
    print("b = ", luv[0, 0, 2])
    
