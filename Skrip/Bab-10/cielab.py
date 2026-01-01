# Contoh konversi dari GBR ke CIELAB

import cv2

citra = cv2.imread('baboon.png')
if not citra is None:
    # Konversi ke CIELAB
    lab = cv2.cvtColor(citra, cv2.COLOR_BGR2Lab)
    
    print("Informasi untuk piksel di pojok kiri-atas:")
    print("L = ", lab[0, 0, 0])
    print("a = ", lab[0, 0, 1])
    print("b = ", lab[0, 0, 2])
    
