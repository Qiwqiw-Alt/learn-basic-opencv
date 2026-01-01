import cv2
import numpy as np

citra = cv2.imread("citra-biner/img/hello2.png", 0)
citraKontur = np.zeros((citra.shape[0], citra.shape[1], 3), np.uint8)

#kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE) #kontur eksternal
kontur, hirearki = cv2.findContours(citra, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE) #kontur internal

warna = [(230, 216, 173), (255, 255, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]

for i in range(len(kontur)):
    cv2.drawContours(citraKontur, kontur, i,  warna[i % 5], 2)

citraRGB = cv2.merge((citra, citra, citra))
hasil = np.hstack((citraRGB, citraKontur))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()