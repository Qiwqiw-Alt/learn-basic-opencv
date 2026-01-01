# Contoh penggunaan irisan untuk mengubah
#    suatu bagian pada citra

import cv2

citra = cv2.imread('peppers.png')
citra[180:490, 170:425] = [255, 0, 0]
cv2.imshow('Hasil', citra)
cv2.waitKey(0) 