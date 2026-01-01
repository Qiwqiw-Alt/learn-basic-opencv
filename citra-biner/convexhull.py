import cv2

citra = cv2.imread("citra-biner/img/ghost.png", 0)

citraWarna = cv2.merge((citra, citra, citra))

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

convex = cv2.convexHull(kontur[0])

cv2.drawContours(citraWarna, [convex], -1, (255, 255, 0), 5)

cv2.imshow("Hasil", citraWarna)
cv2.waitKey(0)