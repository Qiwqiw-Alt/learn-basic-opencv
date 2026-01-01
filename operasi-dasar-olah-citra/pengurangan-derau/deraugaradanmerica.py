import cv2
import numpy as np
import random as rd

prob = 0.1
citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg", 0)

derau = citra.copy()

for baris in range(0, citra.shape[0]):
    for kolom in range(0, citra.shape[1]):
        nilaiAcak = rd.random()
        if nilaiAcak < prob / 2:
            derau[baris, kolom] = 0
        elif nilaiAcak > prob / 2 and nilaiAcak <= prob:
            derau[baris, kolom] = 255

hasil = np.hstack((citra, derau))
cv2.imwrite("operasi-dasar-olah-citra/img/jalan_redup-derau-0.1.jpg", derau)

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()