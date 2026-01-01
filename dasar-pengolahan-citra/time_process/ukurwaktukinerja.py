import cv2
import numpy as np

citra = cv2.imread("img/goldhill.jpg", 0)
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[1] // 4))

#proses 1
awal1 = cv2.getTickCount()

hasil1 = np.zeros((citra_kecil.shape[0], citra_kecil.shape[1]), np.uint8)

for baris in range(citra_kecil.shape[0]):
    for kolom in range (citra_kecil.shape[1]):
        hasil1[baris, kolom] = 255 - citra_kecil[baris, kolom]

akhir1 = cv2.getTickCount()
print("Waktu proses pertama: ", (akhir1 - awal1) / cv2.getTickFrequency())

#proses 2
awal2 = cv2.getTickCount()

hasil2 = 255 - citra_kecil

akhir2 = cv2.getTickCount()
print("Waktu proses kedua: ", (akhir2 - awal2) / cv2.getTickFrequency())