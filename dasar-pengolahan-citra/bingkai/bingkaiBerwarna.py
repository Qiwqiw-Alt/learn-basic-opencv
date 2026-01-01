import cv2

citra = cv2.imread("img/goldhill.jpg", 1)

lebar_kecil = citra.shape[1] // 4
tinggi_kecil = citra.shape[0] // 4

citra_kecil = cv2.resize(citra, (lebar_kecil, tinggi_kecil))

#Bingkai
TEBAL = 20
HITAM = [0, 0, 0]                                                                                                                    


jumBaris = tinggi_kecil
jumKolom = lebar_kecil

for baris in range (TEBAL):
    for kolom in range (jumKolom):
        citra_kecil[baris, kolom] = HITAM

for baris in range (jumBaris - TEBAL - 1, jumBaris):
    for kolom in range (jumKolom):
        citra_kecil[baris, kolom] = HITAM

for baris in range (TEBAL, jumBaris - TEBAL - 1):
    for kolom in range (TEBAL):
        citra_kecil[baris, kolom] = HITAM

for baris in range (TEBAL, jumBaris - TEBAL - 1):
    for kolom in range (jumKolom - TEBAL - 1, jumKolom):
        citra_kecil[baris, kolom] = HITAM

cv2.imshow("Bingkai: ", citra_kecil)
cv2.waitKey(0)
cv2.destroyAllWindows()