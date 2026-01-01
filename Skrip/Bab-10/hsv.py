# Contoh konversi dari GBR ke HSV

import cv2

citra = cv2.imread('baboon.png')
if not citra is None:
    # Konversi ke HSV
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)
    
    print("Informasi untuk piksel di pojok kiri-atas:")
    print("H = ", hsv[0, 0, 0])
    print("S = ", hsv[0, 0, 1])
    print("V = ", hsv[0, 0, 2])
    
