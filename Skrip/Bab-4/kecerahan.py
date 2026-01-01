# Pengaturan kecerahan

import cv2

citra = cv2.imread('goldhill.png', 0)
cv2.imshow('Cira asli', citra)

hasil = citra + 50
cv2.imshow('Cira hasil', hasil)

cv2.waitKey(0)
