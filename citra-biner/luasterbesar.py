import cv2

citra = cv2.imread("citra-biner/img/hello2.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

for i in range(len(kontur)):
    luas = cv2.contourArea(kontur[i])
    if i == 0:
        posisi = 1
        terbesar = luas
    elif luas > terbesar:
        posisi = i
        terbesar = luas

for i in range(len(kontur)):
    if i != posisi:
        cv2.drawContours(citraBerwarna, kontur, i, (0, 0, 0), -1)

cv2.imshow("hasil", citraBerwarna)
cv2.waitKey(0)
cv2.destroyAllWindows()