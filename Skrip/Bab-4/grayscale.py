# Pembacaan baboon.png dalam bentuk skala keabu-abuan

import cv2

citra = cv2.imread('baboon.png', cv2.IMREAD_GRAYSCALE)
if not citra is None:
    cv2.imshow('Gambar baboon.png', citra)
    cv2.waitKey(0)
           
    