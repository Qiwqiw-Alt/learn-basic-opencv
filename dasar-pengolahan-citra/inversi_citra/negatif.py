import cv2
import numpy as np

citra = cv2.imread("img/goldhill.jpg", 0)
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))

hasil = 255 - citra_kecil

cv2.imshow("Asli: ", citra_kecil)
cv2.imshow("Negatif: ", hasil)

cv2.waitKey(0)
cv2.destroyAllWindows()