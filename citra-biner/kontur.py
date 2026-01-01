import cv2
import numpy as np


citra = cv2.imread("citra-biner/img/hello2.png", 0)
citraKontur = np.zeros((citra.shape[0], citra.shape[1], 3), np.uint8)

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

cv2.drawContours(citraKontur, kontur, -1, (0, 255, 0), 2)

citraRGB = cv2.merge((citra, citra, citra))
hasil = np.hstack((citraRGB, citraKontur))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()