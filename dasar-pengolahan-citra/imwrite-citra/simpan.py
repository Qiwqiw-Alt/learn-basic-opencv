import cv2

citra = cv2.imread("img/goldhill.jpg", -1)
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))
berkas = "goldhill.jpg"

FONT = cv2.FONT_HERSHEY_DUPLEX
SIZE = 2
BOLD = 1

info1, info2 = cv2.getTextSize("goldhill.jpg", FONT, SIZE, BOLD)

posisiX = (citra_kecil.shape[1] - info1[0]) // 2
posisiY = (citra_kecil.shape[0] - info1[1]) // 2 + info1[1]

cv2.putText(citra_kecil, "goldhill.jpg", (posisiX, posisiY), FONT, SIZE, (255, 255, 255), BOLD)

cv2.imwrite("img/hasil.jpg", citra_kecil)
cv2.imshow("Hasil", citra_kecil)
cv2.waitKey(0)
cv2.destroyAllWindows()