import cv2
import numpy as np

citra = cv2.imread("citra-biner/img/ghost.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

kontur, hireariki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

x, y, lebar, tinggi = cv2.boundingRect(kontur[0])

cv2.rectangle(citraBerwarna, (x, y), (x + lebar, y + tinggi), (255, 255, 0), 2)

persegiPanjang = cv2.minAreaRect(kontur[0])
kotak = cv2.boxPoints(persegiPanjang)
kotak = np.int32(kotak)
cv2.drawContours(citraBerwarna, [kotak], 0, (128, 128, 128), 2)

cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey(0)
cv2.destroyAllWindows()