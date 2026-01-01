import cv2
import numpy as np
import random as rd

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg", 0)
sigma = 10
mu = 0

derau = citra.copy()

for baris in range(0, citra.shape[0]):
    for kolom in range(0, citra.shape[1]):
        nilaiBaru = derau[baris, kolom] + rd.gauss(mu, sigma)

        if nilaiBaru > 255:
            nilaiBaru = 255
        else:
                if nilaiBaru < 0:
                    nilaiBaru = 0

        derau[baris, kolom] = int(nilaiBaru)

hasil = np.hstack((citra, derau))
cv2.imwrite("operasi-dasar-olah-citra/img/jalan_redup-derau-gauss-10.jpg", derau)

cv2.imshow("hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()