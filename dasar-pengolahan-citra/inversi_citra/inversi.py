import cv2
import numpy as np

citra = cv2.imread("img/goldhill.jpg", 0)
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))

jumBaris = citra_kecil.shape[0]
jumKolom = citra_kecil.shape[1]
hasil = np.zeros((jumBaris, jumKolom), np.uint8)

for baris in range (jumBaris):
    for kolom in range (jumKolom):
        hasil[baris, kolom] = 255 - citra_kecil[baris, kolom]

cv2.imshow("Citra asal: ", citra_kecil)
cv2.imshow("Inversi: ", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()