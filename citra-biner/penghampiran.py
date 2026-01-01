import cv2

citra = cv2.imread("citra-biner/img/ghost.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

print("Jumlah pixel semula:", len(kontur[0]))

epsilon = 0.01 * cv2.arcLength(kontur[0], True)
approx = cv2.approxPolyDP(kontur[0], epsilon, True)

print("Jumlah pixel sekarang: ", len(approx))

cv2.drawContours(citraBerwarna, approx, -1, (255, 0, 255), 8)

cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey(0)
cv2.destroyAllWindows()