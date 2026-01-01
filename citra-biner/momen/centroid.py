import cv2

citra = cv2.imread("citra-biner/img/hello2.png", 0)

citraWarna = cv2.merge((citra, citra, citra))

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

for k in kontur:
    mom = cv2.moments(k)

    x = int(mom["m10"] / mom["m00"])
    y = int(mom["m01"] / mom["m00"])

    cv2.circle(citraWarna, (x, y), 3, (255, 255, 0), -1)

cv2.imshow("Hasil", citraWarna)
cv2.waitKey(0)