# Contoh konversi dari GBR ke HLS

import cv2

citra = cv2.imread('baboon.png')
if not citra is None:
    # Konversi ke YCrCb
    hls = cv2.cvtColor(citra, cv2.COLOR_BGR2HLS)
    
    print("Informasi untuk piksel di pojok kiri-atas:")
    print("H = ", hls[0, 0, 0])
    print("S = ", hls[0, 0, 1])
    print("V = ", hls[0, 0, 2])
    
