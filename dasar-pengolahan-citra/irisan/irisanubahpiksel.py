import cv2

citra = cv2.imread("img/goldhill.jpg", -1)
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))

citra_kecil[45:140, 35:90] = [255, 0, 0]
cv2.imshow("citra_kecil: ", citra_kecil)
cv2.waitKey(0)
cv2.destroyAllWindows()