import cv2

citra = cv2.imread("histogram/img/jalan_redup.jpg")
citra_kecil = cv2.resize(citra, (int(citra.shape[1] * 0.5), int(citra.shape[0] * 0.5)))

cv2.imshow("aseli", citra)
cv2.imshow("kecil", citra_kecil)

cv2.waitKey(0)
cv2.destroyAllWindows()