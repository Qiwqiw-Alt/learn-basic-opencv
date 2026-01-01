import cv2
import numpy as np

citra = cv2.imread("citra-biner/img/ghost.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

elips = cv2.fitEllipse(kontur[0])
cv2.ellipse(citraBerwarna, elips, (255, 255, 0), 2)

cv2.imshow("hasil", citraBerwarna)
cv2.waitKey(0)
cv2.destroyAllWindows()