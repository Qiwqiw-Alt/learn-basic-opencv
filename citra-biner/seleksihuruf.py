import cv2
import numpy as np

citra = cv2.imread("citra-biner/img/hello2.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))
kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

minKountur = 50
maxKontur = 100

for i in range(len(kontur)):
    panjangKontur = len(kontur[i])
    if (panjangKontur >= minKountur) and (panjangKontur <= maxKontur):
        cv2.drawContours(citraBerwarna, kontur, i, (255, 255, 0), 3)

cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey(0)
cv2.destroyAllWindows()