import cv2
import numpy as np

citra = cv2.imread("img/goldhill.jpg", 0)
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))

copy1 = np.zeros((citra_kecil.shape[0], citra_kecil.shape[1]), np.uint8)


for baris in range (citra_kecil.shape[0]):
    for kolom in range (citra_kecil.shape[1]):
        copy1[baris, kolom] = citra_kecil[baris, kolom] + 50

copy2 = citra_kecil + 50

cv2.imshow("copy1: ", copy1) 
cv2.imshow("copy2: ", copy2) #tidak error karena tidak pakai numpy, tapi hasilnya yang error
cv2.waitKey(0)
cv2.destroyAllWindows()