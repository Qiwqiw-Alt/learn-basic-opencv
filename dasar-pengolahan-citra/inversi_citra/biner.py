import cv2
import numpy as np

citra = cv2.imread("img/goldhill.jpg", 0)
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))

hasil = np.zeros((citra_kecil.shape[0], citra_kecil.shape[1]), np.uint8)
ambang = 128

for baris in range (citra_kecil.shape[0]):
    for kolom in range (citra_kecil.shape[1]):
        if ambang <= citra_kecil[baris, kolom]:
            hasil[baris, kolom] = 255
            
cv2.imshow("Asli: ", citra_kecil)
cv2.imshow("Biner: ", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()