import cv2
import numpy as np

citra = cv2.imread("citra-biner/img/ghost.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

(x, y), r = cv2.minEnclosingCircle(kontur[0])

pusat = (int(x), int(y))
r = int(r)
cv2.circle(citraBerwarna, pusat, r, (255, 255, 0), 2)

cv2.imshow("hasil", citraBerwarna)
cv2.waitKey(0)
cv2.destroyAllWindows()